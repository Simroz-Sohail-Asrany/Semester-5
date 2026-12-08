#!/usr/bin/env bash
set -euo pipefail
if [[ $EUID -ne 0 ]]; then echo 'Run with sudo'; exit 1; fi
# Remove namespaces from a previous run
if [[ ${1:-} == clean ]]; then
  ip netns del cn16s-r-HQ 2>/dev/null || true
  ip netns del cn16s-pc-HQ 2>/dev/null || true
  ip netns del cn16s-r-B1 2>/dev/null || true
  ip netns del cn16s-pc-B1 2>/dev/null || true
  ip netns del cn16s-r-B2 2>/dev/null || true
  ip netns del cn16s-pc-B2 2>/dev/null || true
  ip netns del cn16s-r-B3 2>/dev/null || true
  ip netns del cn16s-pc-B3 2>/dev/null || true
  exit 0
fi
ip netns del cn16s-r-HQ 2>/dev/null || true
ip netns add cn16s-r-HQ
ip -n cn16s-r-HQ link set lo up
ip netns del cn16s-pc-HQ 2>/dev/null || true
ip netns add cn16s-pc-HQ
ip -n cn16s-pc-HQ link set lo up
ip link add v0r type veth peer name v0p
ip link set v0r netns cn16s-r-HQ
ip link set v0p netns cn16s-pc-HQ
ip -n cn16s-r-HQ link set v0r up
ip -n cn16s-pc-HQ link set v0p up
ip -n cn16s-r-HQ addr add 192.168.0.1/26 dev v0r
ip -n cn16s-pc-HQ addr add 192.168.0.2/26 dev v0p
ip -n cn16s-r-HQ -6 addr add 2001:db8:abcd::1/64 dev v0r
ip -n cn16s-pc-HQ -6 addr add 2001:db8:abcd::10/64 dev v0p
ip -n cn16s-pc-HQ route add default via 192.168.0.1
ip -n cn16s-pc-HQ -6 route add default via 2001:db8:abcd::1
ip netns exec cn16s-r-HQ sysctl -qw net.ipv4.ip_forward=1
ip netns exec cn16s-r-HQ sysctl -qw net.ipv6.conf.all.forwarding=1
ip netns del cn16s-r-B1 2>/dev/null || true
ip netns add cn16s-r-B1
ip -n cn16s-r-B1 link set lo up
ip netns del cn16s-pc-B1 2>/dev/null || true
ip netns add cn16s-pc-B1
ip -n cn16s-pc-B1 link set lo up
ip link add v1r type veth peer name v1p
ip link set v1r netns cn16s-r-B1
ip link set v1p netns cn16s-pc-B1
ip -n cn16s-r-B1 link set v1r up
ip -n cn16s-pc-B1 link set v1p up
ip -n cn16s-r-B1 addr add 192.168.0.65/27 dev v1r
ip -n cn16s-pc-B1 addr add 192.168.0.66/27 dev v1p
ip -n cn16s-r-B1 -6 addr add 2001:db8:abcd:100::1/64 dev v1r
ip -n cn16s-pc-B1 -6 addr add 2001:db8:abcd:100::10/64 dev v1p
ip -n cn16s-pc-B1 route add default via 192.168.0.65
ip -n cn16s-pc-B1 -6 route add default via 2001:db8:abcd:100::1
ip netns exec cn16s-r-B1 sysctl -qw net.ipv4.ip_forward=1
ip netns exec cn16s-r-B1 sysctl -qw net.ipv6.conf.all.forwarding=1
ip netns del cn16s-r-B2 2>/dev/null || true
ip netns add cn16s-r-B2
ip -n cn16s-r-B2 link set lo up
ip netns del cn16s-pc-B2 2>/dev/null || true
ip netns add cn16s-pc-B2
ip -n cn16s-pc-B2 link set lo up
ip link add v2r type veth peer name v2p
ip link set v2r netns cn16s-r-B2
ip link set v2p netns cn16s-pc-B2
ip -n cn16s-r-B2 link set v2r up
ip -n cn16s-pc-B2 link set v2p up
ip -n cn16s-r-B2 addr add 192.168.0.97/28 dev v2r
ip -n cn16s-pc-B2 addr add 192.168.0.98/28 dev v2p
ip -n cn16s-r-B2 -6 addr add 2001:db8:abcd:200::1/64 dev v2r
ip -n cn16s-pc-B2 -6 addr add 2001:db8:abcd:200::10/64 dev v2p
ip -n cn16s-pc-B2 route add default via 192.168.0.97
ip -n cn16s-pc-B2 -6 route add default via 2001:db8:abcd:200::1
ip netns exec cn16s-r-B2 sysctl -qw net.ipv4.ip_forward=1
ip netns exec cn16s-r-B2 sysctl -qw net.ipv6.conf.all.forwarding=1
ip netns del cn16s-r-B3 2>/dev/null || true
ip netns add cn16s-r-B3
ip -n cn16s-r-B3 link set lo up
ip netns del cn16s-pc-B3 2>/dev/null || true
ip netns add cn16s-pc-B3
ip -n cn16s-pc-B3 link set lo up
ip link add v3r type veth peer name v3p
ip link set v3r netns cn16s-r-B3
ip link set v3p netns cn16s-pc-B3
ip -n cn16s-r-B3 link set v3r up
ip -n cn16s-pc-B3 link set v3p up
ip -n cn16s-r-B3 addr add 192.168.0.113/29 dev v3r
ip -n cn16s-pc-B3 addr add 192.168.0.114/29 dev v3p
ip -n cn16s-r-B3 -6 addr add 2001:db8:abcd:300::1/64 dev v3r
ip -n cn16s-pc-B3 -6 addr add 2001:db8:abcd:300::10/64 dev v3p
ip -n cn16s-pc-B3 route add default via 192.168.0.113
ip -n cn16s-pc-B3 -6 route add default via 2001:db8:abcd:300::1
ip netns exec cn16s-r-B3 sysctl -qw net.ipv4.ip_forward=1
ip netns exec cn16s-r-B3 sysctl -qw net.ipv6.conf.all.forwarding=1
ip link add w0l type veth peer name w0r
ip link set w0l netns cn16s-r-HQ
ip link set w0r netns cn16s-r-B1
ip -n cn16s-r-HQ link set w0l up
ip -n cn16s-r-B1 link set w0r up
ip -n cn16s-r-HQ addr add 192.168.0.121/30 dev w0l
ip -n cn16s-r-HQ -6 addr add 2001:db8:abcd:ff00::1/64 dev w0l
ip -n cn16s-r-B1 addr add 192.168.0.122/30 dev w0r
ip -n cn16s-r-B1 -6 addr add 2001:db8:abcd:ff00::2/64 dev w0r
ip netns exec cn16s-r-HQ tc qdisc replace dev w0l root netem loss "${LOSS:-0}%" delay "${DELAY:-0}ms"
ip netns exec cn16s-r-B1 tc qdisc replace dev w0r root netem loss "${LOSS:-0}%" delay "${DELAY:-0}ms"
ip link add w1l type veth peer name w1r
ip link set w1l netns cn16s-r-B1
ip link set w1r netns cn16s-r-B2
ip -n cn16s-r-B1 link set w1l up
ip -n cn16s-r-B2 link set w1r up
ip -n cn16s-r-B1 addr add 192.168.0.125/30 dev w1l
ip -n cn16s-r-B1 -6 addr add 2001:db8:abcd:ff01::1/64 dev w1l
ip -n cn16s-r-B2 addr add 192.168.0.126/30 dev w1r
ip -n cn16s-r-B2 -6 addr add 2001:db8:abcd:ff01::2/64 dev w1r
ip netns exec cn16s-r-B1 tc qdisc replace dev w1l root netem loss "${LOSS:-0}%" delay "${DELAY:-0}ms"
ip netns exec cn16s-r-B2 tc qdisc replace dev w1r root netem loss "${LOSS:-0}%" delay "${DELAY:-0}ms"
ip link add w2l type veth peer name w2r
ip link set w2l netns cn16s-r-B2
ip link set w2r netns cn16s-r-B3
ip -n cn16s-r-B2 link set w2l up
ip -n cn16s-r-B3 link set w2r up
ip -n cn16s-r-B2 addr add 192.168.0.129/30 dev w2l
ip -n cn16s-r-B2 -6 addr add 2001:db8:abcd:ff02::1/64 dev w2l
ip -n cn16s-r-B3 addr add 192.168.0.130/30 dev w2r
ip -n cn16s-r-B3 -6 addr add 2001:db8:abcd:ff02::2/64 dev w2r
ip netns exec cn16s-r-B2 tc qdisc replace dev w2l root netem loss "${LOSS:-0}%" delay "${DELAY:-0}ms"
ip netns exec cn16s-r-B3 tc qdisc replace dev w2r root netem loss "${LOSS:-0}%" delay "${DELAY:-0}ms"
ip -n cn16s-r-HQ route add 192.168.0.64/27 via 192.168.0.122
ip -n cn16s-r-HQ -6 route add 2001:db8:abcd:100::/64 via 2001:db8:abcd:ff00::2
ip -n cn16s-r-HQ route add 192.168.0.96/28 via 192.168.0.122
ip -n cn16s-r-HQ -6 route add 2001:db8:abcd:200::/64 via 2001:db8:abcd:ff00::2
ip -n cn16s-r-HQ route add 192.168.0.112/29 via 192.168.0.122
ip -n cn16s-r-HQ -6 route add 2001:db8:abcd:300::/64 via 2001:db8:abcd:ff00::2
ip -n cn16s-r-HQ route add 192.168.0.124/30 via 192.168.0.122
ip -n cn16s-r-HQ -6 route add 2001:db8:abcd:ff01::/64 via 2001:db8:abcd:ff00::2
ip -n cn16s-r-HQ route add 192.168.0.128/30 via 192.168.0.122
ip -n cn16s-r-HQ -6 route add 2001:db8:abcd:ff02::/64 via 2001:db8:abcd:ff00::2
ip -n cn16s-r-B1 route add 192.168.0.0/26 via 192.168.0.121
ip -n cn16s-r-B1 -6 route add 2001:db8:abcd::/64 via 2001:db8:abcd:ff00::1
ip -n cn16s-r-B1 route add 192.168.0.96/28 via 192.168.0.126
ip -n cn16s-r-B1 -6 route add 2001:db8:abcd:200::/64 via 2001:db8:abcd:ff01::2
ip -n cn16s-r-B1 route add 192.168.0.112/29 via 192.168.0.126
ip -n cn16s-r-B1 -6 route add 2001:db8:abcd:300::/64 via 2001:db8:abcd:ff01::2
ip -n cn16s-r-B1 route add 192.168.0.128/30 via 192.168.0.126
ip -n cn16s-r-B1 -6 route add 2001:db8:abcd:ff02::/64 via 2001:db8:abcd:ff01::2
ip -n cn16s-r-B2 route add 192.168.0.0/26 via 192.168.0.125
ip -n cn16s-r-B2 -6 route add 2001:db8:abcd::/64 via 2001:db8:abcd:ff01::1
ip -n cn16s-r-B2 route add 192.168.0.64/27 via 192.168.0.125
ip -n cn16s-r-B2 -6 route add 2001:db8:abcd:100::/64 via 2001:db8:abcd:ff01::1
ip -n cn16s-r-B2 route add 192.168.0.112/29 via 192.168.0.130
ip -n cn16s-r-B2 -6 route add 2001:db8:abcd:300::/64 via 2001:db8:abcd:ff02::2
ip -n cn16s-r-B2 route add 192.168.0.120/30 via 192.168.0.125
ip -n cn16s-r-B2 -6 route add 2001:db8:abcd:ff00::/64 via 2001:db8:abcd:ff01::1
ip -n cn16s-r-B3 route add 192.168.0.0/26 via 192.168.0.129
ip -n cn16s-r-B3 -6 route add 2001:db8:abcd::/64 via 2001:db8:abcd:ff02::1
ip -n cn16s-r-B3 route add 192.168.0.64/27 via 192.168.0.129
ip -n cn16s-r-B3 -6 route add 2001:db8:abcd:100::/64 via 2001:db8:abcd:ff02::1
ip -n cn16s-r-B3 route add 192.168.0.96/28 via 192.168.0.129
ip -n cn16s-r-B3 -6 route add 2001:db8:abcd:200::/64 via 2001:db8:abcd:ff02::1
ip -n cn16s-r-B3 route add 192.168.0.120/30 via 192.168.0.129
ip -n cn16s-r-B3 -6 route add 2001:db8:abcd:ff00::/64 via 2001:db8:abcd:ff02::1
ip -n cn16s-r-B3 route add 192.168.0.124/30 via 192.168.0.129
ip -n cn16s-r-B3 -6 route add 2001:db8:abcd:ff01::/64 via 2001:db8:abcd:ff02::1
# Wait for IPv6 Duplicate Address Detection before starting reachability tests.
sleep 2
echo 'Built S with 4 routers. Set LOSS/DELAY before sudo -E ./setup_network.sh'
echo 'To clean up: sudo bash setup_network.sh clean'
