import socket
import struct
import random

DNS_PORT = 53
TIMEOUT_SECONDS = 5


def encode_domain_name(domain_name):
    encoded = b''

    for label in domain_name.strip('.').split('.'):
        length = len(label)

        if length == 0 or length > 63:
            raise ValueError(
                f"Invalid label in domain name: '{label}'"
            )

        encoded += struct.pack('!B', length)
        encoded += label.encode('ascii')

    encoded += b'\x00'

    return encoded


def build_dns_query(domain_name, transaction_id):
    flags = 0x0100 

    qdcount = 1
    ancount = 0
    nscount = 0
    arcount = 0

    header = struct.pack(
        '!HHHHHH',
        transaction_id,
        flags,
        qdcount,
        ancount,
        nscount,
        arcount
    )

    qname = encode_domain_name(domain_name)

    qtype = 1
    qclass = 1 

    question = qname + struct.pack('!HH', qtype, qclass)

    return header + question


def decode_domain_name(data, offset):
    labels = []
    jumped = False
    jump_return_offset = 0

    while True:
        length = data[offset]

        if (length & 0xC0) == 0xC0:

            if not jumped:
                jump_return_offset = offset + 2

            pointer = struct.unpack(
                '!H',
                data[offset:offset + 2]
            )[0]

            offset = pointer & 0x3FFF
            jumped = True

            continue

        if length == 0:
            offset += 1
            break

        offset += 1

        labels.append(
            data[offset:offset + length].decode(
                'ascii',
                errors='replace'
            )
        )

        offset += length

    name = '.'.join(labels)

    final_offset = (
        jump_return_offset
        if jumped
        else offset
    )

    return name, final_offset


def parse_dns_response(data, expected_txn_id):

    if len(data) < 12:
        raise ValueError(
            "Response shorter than a valid DNS header (12 bytes)."
        )

    txn_id, flags, qdcount, ancount, nscount, arcount = struct.unpack(
        '!HHHHHH',
        data[:12]
    )

    if txn_id != expected_txn_id:
        raise ValueError(
            "Transaction ID mismatch - discarding response."
        )

    rcode = flags & 0xF
    aa = (flags >> 10) & 0x1
    tc = (flags >> 9) & 0x1
    ra = (flags >> 7) & 0x1

    rcode_meanings = {
        0: "NOERROR",
        1: "FORMERR",
        2: "SERVFAIL",
        3: "NXDOMAIN",
        4: "NOTIMP",
        5: "REFUSED"
    }

    rcode_text = rcode_meanings.get(
        rcode,
        f"UNKNOWN({rcode})"
    )

    offset = 12

    # Question Section

    if qdcount < 1:
        raise ValueError(
            "Response has no question section."
        )

    qname, offset = decode_domain_name(
        data,
        offset
    )

    qtype, qclass = struct.unpack(
        '!HH',
        data[offset:offset + 4]
    )

    offset += 4

    # Answer Section

    answers = []

    for _ in range(ancount):

        name, offset = decode_domain_name(
            data,
            offset
        )

        if offset + 10 > len(data):
            raise ValueError(
                "Truncated / malformed answer record."
            )

        rtype, rclass, ttl, rdlength = struct.unpack(
            '!HHIH',
            data[offset:offset + 10]
        )

        offset += 10

        rdata = data[offset:offset + rdlength]

        record = {
            'name': name,
            'type': rtype,
            'ttl': ttl
        }

        # A record
        if rtype == 1 and rdlength == 4:
            record['address'] = '.'.join(
                str(b)
                for b in rdata
            )

        # CNAME record
        elif rtype == 5:
            cname, _ = decode_domain_name(
                data,
                offset
            )

            record['cname'] = cname

        # Other record types
        else:
            record['raw'] = rdata.hex()

        answers.append(record)

        offset += rdlength

    return {
        'transaction_id': txn_id,
        'qname': qname,
        'qtype': qtype,
        'rcode': rcode,
        'rcode_text': rcode_text,
        'aa': aa,
        'tc': tc,
        'ra': ra,
        'ancount': ancount,
        'answers': answers
    }


def query_dns_server(domain_name, dns_server_ip):

    transaction_id = random.randint(0, 65535)

    packet = build_dns_query(
        domain_name,
        transaction_id
    )

    sock = socket.socket(
        socket.AF_INET,
        socket.SOCK_DGRAM
    )

    sock.settimeout(TIMEOUT_SECONDS)

    try:
        sock.sendto(
            packet,
            (dns_server_ip, DNS_PORT)
        )

        response, _ = sock.recvfrom(4096)

    except socket.timeout:
        print(
            f" [ERROR] Request timed out - "
            f"no response from {dns_server_ip}."
        )

        return None

    except socket.gaierror:
        print(
            f" [ERROR] Invalid DNS server address: "
            f"{dns_server_ip}"
        )

        return None

    finally:
        sock.close()

    try:
        return parse_dns_response(
            response,
            transaction_id
        )

    except ValueError as err:
        print(
            f" [ERROR] Malformed response: {err}"
        )

        return None


def display_result(result):

    if result is None:
        return

    print(
        f" Transaction ID : "
        f"{result['transaction_id']}"
    )

    print(
        f" Query Name : "
        f"{result['qname']}"
    )

    print(
        f" Query Type : "
        f"{'A' if result['qtype'] == 1 else result['qtype']}"
    )

    print(
        f" Response Status : "
        f"{result['rcode_text']}"
    )

    print(
        f" Answer Count : "
        f"{result['ancount']}"
    )

    if result['rcode'] != 0:
        print(
            " No valid answer - "
            "server returned an error status."
        )

        return

    if not result['answers']:
        print(
            " No answer records present "
            "in the response."
        )

        return

    for i, ans in enumerate(
        result['answers'],
        start=1
    ):
        print(f" --- Answer {i} ---")

        print(
            f" Name : {ans['name']} "
            f"TTL : {ans['ttl']}s"
        )

        if 'address' in ans:
            print(
                f" IPv4 Address : "
                f"{ans['address']}"
            )

        elif 'cname' in ans:
            print(
                f" CNAME -> "
                f"{ans['cname']}"
            )

        else:
            print(
                f" Raw RDATA (hex) : "
                f"{ans['raw']}"
            )


def main():
    print(
        "=== Simple DNS Query Tool "
        "(UDP Socket Programming) ==="
    )

    dns_server_ip = input(
        "Enter DNS server IP address "
        "(e.g., 8.8.8.8): "
    ).strip()

    while True:

        domain_name = input(
            "\nEnter a domain name to resolve "
            "(or 'exit' to quit): "
        ).strip()

        if domain_name.lower() == 'exit':
            print("Exiting program.")
            break

        if not domain_name:
            print(
                " [ERROR] Domain name cannot be empty."
            )

            continue

        try:
            print(
                f"\nQuerying {dns_server_ip} "
                f"for '{domain_name}' ..."
            )

            result = query_dns_server(
                domain_name,
                dns_server_ip
            )

            display_result(result)

        except ValueError as err:
            print(
                f" [ERROR] Invalid domain name: {err}"
            )

        except Exception as err:
            print(
                f" [ERROR] Unexpected error: {err}"
            )


if __name__ == '__main__':
    main()