#!/usr/bin/env bash
set -euo pipefail
if [[ $EUID -ne 0 ]]; then echo 'Run with sudo'; exit 1; fi
# Remove namespaces from a previous run
if [[ ${1:-} == clean ]]; then
  ip netns del cn16m-r-HQ 2>/dev/null || true
  ip netns del cn16m-pc-HQ 2>/dev/null || true
  ip netns del cn16m-r-B1 2>/dev/null || true
  ip netns del cn16m-pc-B1 2>/dev/null || true
  ip netns del cn16m-r-B2 2>/dev/null || true
  ip netns del cn16m-pc-B2 2>/dev/null || true
  ip netns del cn16m-r-B3 2>/dev/null || true
  ip netns del cn16m-pc-B3 2>/dev/null || true
  ip netns del cn16m-r-B4 2>/dev/null || true
  ip netns del cn16m-pc-B4 2>/dev/null || true
  ip netns del cn16m-r-B5 2>/dev/null || true
  ip netns del cn16m-pc-B5 2>/dev/null || true
  exit 0
fi
ip netns del cn16m-r-HQ 2>/dev/null || true
ip netns add cn16m-r-HQ
ip -n cn16m-r-HQ link set lo up
ip netns del cn16m-pc-HQ 2>/dev/null || true
ip netns add cn16m-pc-HQ
ip -n cn16m-pc-HQ link set lo up
ip link add v0r type veth peer name v0p
ip link set v0r netns cn16m-r-HQ
ip link set v0p netns cn16m-pc-HQ
ip -n cn16m-r-HQ link set v0r up
ip -n cn16m-pc-HQ link set v0p up
ip -n cn16m-r-HQ addr add 172.16.0.1/25 dev v0r
ip -n cn16m-pc-HQ addr add 172.16.0.2/25 dev v0p
ip -n cn16m-r-HQ -6 addr add 2001:db8:abce::1/64 dev v0r
ip -n cn16m-pc-HQ -6 addr add 2001:db8:abce::10/64 dev v0p
ip -n cn16m-pc-HQ route add default via 172.16.0.1
ip -n cn16m-pc-HQ -6 route add default via 2001:db8:abce::1
ip netns exec cn16m-r-HQ sysctl -qw net.ipv4.ip_forward=1
ip netns exec cn16m-r-HQ sysctl -qw net.ipv6.conf.all.forwarding=1
ip netns del cn16m-r-B1 2>/dev/null || true
ip netns add cn16m-r-B1
ip -n cn16m-r-B1 link set lo up
ip netns del cn16m-pc-B1 2>/dev/null || true
ip netns add cn16m-pc-B1
ip -n cn16m-pc-B1 link set lo up
ip link add v1r type veth peer name v1p
ip link set v1r netns cn16m-r-B1
ip link set v1p netns cn16m-pc-B1
ip -n cn16m-r-B1 link set v1r up
ip -n cn16m-pc-B1 link set v1p up
ip -n cn16m-r-B1 addr add 172.16.0.129/26 dev v1r
ip -n cn16m-pc-B1 addr add 172.16.0.130/26 dev v1p
ip -n cn16m-r-B1 -6 addr add 2001:db8:abce:100::1/64 dev v1r
ip -n cn16m-pc-B1 -6 addr add 2001:db8:abce:100::10/64 dev v1p
ip -n cn16m-pc-B1 route add default via 172.16.0.129
ip -n cn16m-pc-B1 -6 route add default via 2001:db8:abce:100::1
ip netns exec cn16m-r-B1 sysctl -qw net.ipv4.ip_forward=1
ip netns exec cn16m-r-B1 sysctl -qw net.ipv6.conf.all.forwarding=1
ip netns del cn16m-r-B2 2>/dev/null || true
ip netns add cn16m-r-B2
ip -n cn16m-r-B2 link set lo up
ip netns del cn16m-pc-B2 2>/dev/null || true
ip netns add cn16m-pc-B2
ip -n cn16m-pc-B2 link set lo up
ip link add v2r type veth peer name v2p
ip link set v2r netns cn16m-r-B2
ip link set v2p netns cn16m-pc-B2
ip -n cn16m-r-B2 link set v2r up
ip -n cn16m-pc-B2 link set v2p up
ip -n cn16m-r-B2 addr add 172.16.0.193/26 dev v2r
ip -n cn16m-pc-B2 addr add 172.16.0.194/26 dev v2p
ip -n cn16m-r-B2 -6 addr add 2001:db8:abce:200::1/64 dev v2r
ip -n cn16m-pc-B2 -6 addr add 2001:db8:abce:200::10/64 dev v2p
ip -n cn16m-pc-B2 route add default via 172.16.0.193
ip -n cn16m-pc-B2 -6 route add default via 2001:db8:abce:200::1
ip netns exec cn16m-r-B2 sysctl -qw net.ipv4.ip_forward=1
ip netns exec cn16m-r-B2 sysctl -qw net.ipv6.conf.all.forwarding=1
ip netns del cn16m-r-B3 2>/dev/null || true
ip netns add cn16m-r-B3
ip -n cn16m-r-B3 link set lo up
ip netns del cn16m-pc-B3 2>/dev/null || true
ip netns add cn16m-pc-B3
ip -n cn16m-pc-B3 link set lo up
ip link add v3r type veth peer name v3p
ip link set v3r netns cn16m-r-B3
ip link set v3p netns cn16m-pc-B3
ip -n cn16m-r-B3 link set v3r up
ip -n cn16m-pc-B3 link set v3p up
ip -n cn16m-r-B3 addr add 172.16.1.1/27 dev v3r
ip -n cn16m-pc-B3 addr add 172.16.1.2/27 dev v3p
ip -n cn16m-r-B3 -6 addr add 2001:db8:abce:300::1/64 dev v3r
ip -n cn16m-pc-B3 -6 addr add 2001:db8:abce:300::10/64 dev v3p
ip -n cn16m-pc-B3 route add default via 172.16.1.1
ip -n cn16m-pc-B3 -6 route add default via 2001:db8:abce:300::1
ip netns exec cn16m-r-B3 sysctl -qw net.ipv4.ip_forward=1
ip netns exec cn16m-r-B3 sysctl -qw net.ipv6.conf.all.forwarding=1
ip netns del cn16m-r-B4 2>/dev/null || true
ip netns add cn16m-r-B4
ip -n cn16m-r-B4 link set lo up
ip netns del cn16m-pc-B4 2>/dev/null || true
ip netns add cn16m-pc-B4
ip -n cn16m-pc-B4 link set lo up
ip link add v4r type veth peer name v4p
ip link set v4r netns cn16m-r-B4
ip link set v4p netns cn16m-pc-B4
ip -n cn16m-r-B4 link set v4r up
ip -n cn16m-pc-B4 link set v4p up
ip -n cn16m-r-B4 addr add 172.16.1.33/28 dev v4r
ip -n cn16m-pc-B4 addr add 172.16.1.34/28 dev v4p
ip -n cn16m-r-B4 -6 addr add 2001:db8:abce:400::1/64 dev v4r
ip -n cn16m-pc-B4 -6 addr add 2001:db8:abce:400::10/64 dev v4p
ip -n cn16m-pc-B4 route add default via 172.16.1.33
ip -n cn16m-pc-B4 -6 route add default via 2001:db8:abce:400::1
ip netns exec cn16m-r-B4 sysctl -qw net.ipv4.ip_forward=1
ip netns exec cn16m-r-B4 sysctl -qw net.ipv6.conf.all.forwarding=1
ip netns del cn16m-r-B5 2>/dev/null || true
ip netns add cn16m-r-B5
ip -n cn16m-r-B5 link set lo up
ip netns del cn16m-pc-B5 2>/dev/null || true
ip netns add cn16m-pc-B5
ip -n cn16m-pc-B5 link set lo up
ip link add v5r type veth peer name v5p
ip link set v5r netns cn16m-r-B5
ip link set v5p netns cn16m-pc-B5
ip -n cn16m-r-B5 link set v5r up
ip -n cn16m-pc-B5 link set v5p up
ip -n cn16m-r-B5 addr add 172.16.1.49/29 dev v5r
ip -n cn16m-pc-B5 addr add 172.16.1.50/29 dev v5p
ip -n cn16m-r-B5 -6 addr add 2001:db8:abce:500::1/64 dev v5r
ip -n cn16m-pc-B5 -6 addr add 2001:db8:abce:500::10/64 dev v5p
ip -n cn16m-pc-B5 route add default via 172.16.1.49
ip -n cn16m-pc-B5 -6 route add default via 2001:db8:abce:500::1
ip netns exec cn16m-r-B5 sysctl -qw net.ipv4.ip_forward=1
ip netns exec cn16m-r-B5 sysctl -qw net.ipv6.conf.all.forwarding=1
ip link add w0l type veth peer name w0r
ip link set w0l netns cn16m-r-HQ
ip link set w0r netns cn16m-r-B1
ip -n cn16m-r-HQ link set w0l up
ip -n cn16m-r-B1 link set w0r up
ip -n cn16m-r-HQ addr add 172.16.1.57/30 dev w0l
ip -n cn16m-r-HQ -6 addr add 2001:db8:abce:ff00::1/64 dev w0l
ip -n cn16m-r-B1 addr add 172.16.1.58/30 dev w0r
ip -n cn16m-r-B1 -6 addr add 2001:db8:abce:ff00::2/64 dev w0r
ip netns exec cn16m-r-HQ tc qdisc replace dev w0l root netem loss "${LOSS:-0}%" delay "${DELAY:-0}ms"
ip netns exec cn16m-r-B1 tc qdisc replace dev w0r root netem loss "${LOSS:-0}%" delay "${DELAY:-0}ms"
ip link add w1l type veth peer name w1r
ip link set w1l netns cn16m-r-B1
ip link set w1r netns cn16m-r-B2
ip -n cn16m-r-B1 link set w1l up
ip -n cn16m-r-B2 link set w1r up
ip -n cn16m-r-B1 addr add 172.16.1.61/30 dev w1l
ip -n cn16m-r-B1 -6 addr add 2001:db8:abce:ff01::1/64 dev w1l
ip -n cn16m-r-B2 addr add 172.16.1.62/30 dev w1r
ip -n cn16m-r-B2 -6 addr add 2001:db8:abce:ff01::2/64 dev w1r
ip netns exec cn16m-r-B1 tc qdisc replace dev w1l root netem loss "${LOSS:-0}%" delay "${DELAY:-0}ms"
ip netns exec cn16m-r-B2 tc qdisc replace dev w1r root netem loss "${LOSS:-0}%" delay "${DELAY:-0}ms"
ip link add w2l type veth peer name w2r
ip link set w2l netns cn16m-r-B2
ip link set w2r netns cn16m-r-B3
ip -n cn16m-r-B2 link set w2l up
ip -n cn16m-r-B3 link set w2r up
ip -n cn16m-r-B2 addr add 172.16.1.65/30 dev w2l
ip -n cn16m-r-B2 -6 addr add 2001:db8:abce:ff02::1/64 dev w2l
ip -n cn16m-r-B3 addr add 172.16.1.66/30 dev w2r
ip -n cn16m-r-B3 -6 addr add 2001:db8:abce:ff02::2/64 dev w2r
ip netns exec cn16m-r-B2 tc qdisc replace dev w2l root netem loss "${LOSS:-0}%" delay "${DELAY:-0}ms"
ip netns exec cn16m-r-B3 tc qdisc replace dev w2r root netem loss "${LOSS:-0}%" delay "${DELAY:-0}ms"
ip link add w3l type veth peer name w3r
ip link set w3l netns cn16m-r-B3
ip link set w3r netns cn16m-r-B4
ip -n cn16m-r-B3 link set w3l up
ip -n cn16m-r-B4 link set w3r up
ip -n cn16m-r-B3 addr add 172.16.1.69/30 dev w3l
ip -n cn16m-r-B3 -6 addr add 2001:db8:abce:ff03::1/64 dev w3l
ip -n cn16m-r-B4 addr add 172.16.1.70/30 dev w3r
ip -n cn16m-r-B4 -6 addr add 2001:db8:abce:ff03::2/64 dev w3r
ip netns exec cn16m-r-B3 tc qdisc replace dev w3l root netem loss "${LOSS:-0}%" delay "${DELAY:-0}ms"
ip netns exec cn16m-r-B4 tc qdisc replace dev w3r root netem loss "${LOSS:-0}%" delay "${DELAY:-0}ms"
ip link add w4l type veth peer name w4r
ip link set w4l netns cn16m-r-B4
ip link set w4r netns cn16m-r-B5
ip -n cn16m-r-B4 link set w4l up
ip -n cn16m-r-B5 link set w4r up
ip -n cn16m-r-B4 addr add 172.16.1.73/30 dev w4l
ip -n cn16m-r-B4 -6 addr add 2001:db8:abce:ff04::1/64 dev w4l
ip -n cn16m-r-B5 addr add 172.16.1.74/30 dev w4r
ip -n cn16m-r-B5 -6 addr add 2001:db8:abce:ff04::2/64 dev w4r
ip netns exec cn16m-r-B4 tc qdisc replace dev w4l root netem loss "${LOSS:-0}%" delay "${DELAY:-0}ms"
ip netns exec cn16m-r-B5 tc qdisc replace dev w4r root netem loss "${LOSS:-0}%" delay "${DELAY:-0}ms"
ip -n cn16m-r-HQ route add 172.16.0.128/26 via 172.16.1.58
ip -n cn16m-r-HQ -6 route add 2001:db8:abce:100::/64 via 2001:db8:abce:ff00::2
ip -n cn16m-r-HQ route add 172.16.0.192/26 via 172.16.1.58
ip -n cn16m-r-HQ -6 route add 2001:db8:abce:200::/64 via 2001:db8:abce:ff00::2
ip -n cn16m-r-HQ route add 172.16.1.0/27 via 172.16.1.58
ip -n cn16m-r-HQ -6 route add 2001:db8:abce:300::/64 via 2001:db8:abce:ff00::2
ip -n cn16m-r-HQ route add 172.16.1.32/28 via 172.16.1.58
ip -n cn16m-r-HQ -6 route add 2001:db8:abce:400::/64 via 2001:db8:abce:ff00::2
ip -n cn16m-r-HQ route add 172.16.1.48/29 via 172.16.1.58
ip -n cn16m-r-HQ -6 route add 2001:db8:abce:500::/64 via 2001:db8:abce:ff00::2
ip -n cn16m-r-HQ route add 172.16.1.60/30 via 172.16.1.58
ip -n cn16m-r-HQ -6 route add 2001:db8:abce:ff01::/64 via 2001:db8:abce:ff00::2
ip -n cn16m-r-HQ route add 172.16.1.64/30 via 172.16.1.58
ip -n cn16m-r-HQ -6 route add 2001:db8:abce:ff02::/64 via 2001:db8:abce:ff00::2
ip -n cn16m-r-HQ route add 172.16.1.68/30 via 172.16.1.58
ip -n cn16m-r-HQ -6 route add 2001:db8:abce:ff03::/64 via 2001:db8:abce:ff00::2
ip -n cn16m-r-HQ route add 172.16.1.72/30 via 172.16.1.58
ip -n cn16m-r-HQ -6 route add 2001:db8:abce:ff04::/64 via 2001:db8:abce:ff00::2
ip -n cn16m-r-B1 route add 172.16.0.0/25 via 172.16.1.57
ip -n cn16m-r-B1 -6 route add 2001:db8:abce::/64 via 2001:db8:abce:ff00::1
ip -n cn16m-r-B1 route add 172.16.0.192/26 via 172.16.1.62
ip -n cn16m-r-B1 -6 route add 2001:db8:abce:200::/64 via 2001:db8:abce:ff01::2
ip -n cn16m-r-B1 route add 172.16.1.0/27 via 172.16.1.62
ip -n cn16m-r-B1 -6 route add 2001:db8:abce:300::/64 via 2001:db8:abce:ff01::2
ip -n cn16m-r-B1 route add 172.16.1.32/28 via 172.16.1.62
ip -n cn16m-r-B1 -6 route add 2001:db8:abce:400::/64 via 2001:db8:abce:ff01::2
ip -n cn16m-r-B1 route add 172.16.1.48/29 via 172.16.1.62
ip -n cn16m-r-B1 -6 route add 2001:db8:abce:500::/64 via 2001:db8:abce:ff01::2
ip -n cn16m-r-B1 route add 172.16.1.64/30 via 172.16.1.62
ip -n cn16m-r-B1 -6 route add 2001:db8:abce:ff02::/64 via 2001:db8:abce:ff01::2
ip -n cn16m-r-B1 route add 172.16.1.68/30 via 172.16.1.62
ip -n cn16m-r-B1 -6 route add 2001:db8:abce:ff03::/64 via 2001:db8:abce:ff01::2
ip -n cn16m-r-B1 route add 172.16.1.72/30 via 172.16.1.62
ip -n cn16m-r-B1 -6 route add 2001:db8:abce:ff04::/64 via 2001:db8:abce:ff01::2
ip -n cn16m-r-B2 route add 172.16.0.0/25 via 172.16.1.61
ip -n cn16m-r-B2 -6 route add 2001:db8:abce::/64 via 2001:db8:abce:ff01::1
ip -n cn16m-r-B2 route add 172.16.0.128/26 via 172.16.1.61
ip -n cn16m-r-B2 -6 route add 2001:db8:abce:100::/64 via 2001:db8:abce:ff01::1
ip -n cn16m-r-B2 route add 172.16.1.0/27 via 172.16.1.66
ip -n cn16m-r-B2 -6 route add 2001:db8:abce:300::/64 via 2001:db8:abce:ff02::2
ip -n cn16m-r-B2 route add 172.16.1.32/28 via 172.16.1.66
ip -n cn16m-r-B2 -6 route add 2001:db8:abce:400::/64 via 2001:db8:abce:ff02::2
ip -n cn16m-r-B2 route add 172.16.1.48/29 via 172.16.1.66
ip -n cn16m-r-B2 -6 route add 2001:db8:abce:500::/64 via 2001:db8:abce:ff02::2
ip -n cn16m-r-B2 route add 172.16.1.56/30 via 172.16.1.61
ip -n cn16m-r-B2 -6 route add 2001:db8:abce:ff00::/64 via 2001:db8:abce:ff01::1
ip -n cn16m-r-B2 route add 172.16.1.68/30 via 172.16.1.66
ip -n cn16m-r-B2 -6 route add 2001:db8:abce:ff03::/64 via 2001:db8:abce:ff02::2
ip -n cn16m-r-B2 route add 172.16.1.72/30 via 172.16.1.66
ip -n cn16m-r-B2 -6 route add 2001:db8:abce:ff04::/64 via 2001:db8:abce:ff02::2
ip -n cn16m-r-B3 route add 172.16.0.0/25 via 172.16.1.65
ip -n cn16m-r-B3 -6 route add 2001:db8:abce::/64 via 2001:db8:abce:ff02::1
ip -n cn16m-r-B3 route add 172.16.0.128/26 via 172.16.1.65
ip -n cn16m-r-B3 -6 route add 2001:db8:abce:100::/64 via 2001:db8:abce:ff02::1
ip -n cn16m-r-B3 route add 172.16.0.192/26 via 172.16.1.65
ip -n cn16m-r-B3 -6 route add 2001:db8:abce:200::/64 via 2001:db8:abce:ff02::1
ip -n cn16m-r-B3 route add 172.16.1.32/28 via 172.16.1.70
ip -n cn16m-r-B3 -6 route add 2001:db8:abce:400::/64 via 2001:db8:abce:ff03::2
ip -n cn16m-r-B3 route add 172.16.1.48/29 via 172.16.1.70
ip -n cn16m-r-B3 -6 route add 2001:db8:abce:500::/64 via 2001:db8:abce:ff03::2
ip -n cn16m-r-B3 route add 172.16.1.56/30 via 172.16.1.65
ip -n cn16m-r-B3 -6 route add 2001:db8:abce:ff00::/64 via 2001:db8:abce:ff02::1
ip -n cn16m-r-B3 route add 172.16.1.60/30 via 172.16.1.65
ip -n cn16m-r-B3 -6 route add 2001:db8:abce:ff01::/64 via 2001:db8:abce:ff02::1
ip -n cn16m-r-B3 route add 172.16.1.72/30 via 172.16.1.70
ip -n cn16m-r-B3 -6 route add 2001:db8:abce:ff04::/64 via 2001:db8:abce:ff03::2
ip -n cn16m-r-B4 route add 172.16.0.0/25 via 172.16.1.69
ip -n cn16m-r-B4 -6 route add 2001:db8:abce::/64 via 2001:db8:abce:ff03::1
ip -n cn16m-r-B4 route add 172.16.0.128/26 via 172.16.1.69
ip -n cn16m-r-B4 -6 route add 2001:db8:abce:100::/64 via 2001:db8:abce:ff03::1
ip -n cn16m-r-B4 route add 172.16.0.192/26 via 172.16.1.69
ip -n cn16m-r-B4 -6 route add 2001:db8:abce:200::/64 via 2001:db8:abce:ff03::1
ip -n cn16m-r-B4 route add 172.16.1.0/27 via 172.16.1.69
ip -n cn16m-r-B4 -6 route add 2001:db8:abce:300::/64 via 2001:db8:abce:ff03::1
ip -n cn16m-r-B4 route add 172.16.1.48/29 via 172.16.1.74
ip -n cn16m-r-B4 -6 route add 2001:db8:abce:500::/64 via 2001:db8:abce:ff04::2
ip -n cn16m-r-B4 route add 172.16.1.56/30 via 172.16.1.69
ip -n cn16m-r-B4 -6 route add 2001:db8:abce:ff00::/64 via 2001:db8:abce:ff03::1
ip -n cn16m-r-B4 route add 172.16.1.60/30 via 172.16.1.69
ip -n cn16m-r-B4 -6 route add 2001:db8:abce:ff01::/64 via 2001:db8:abce:ff03::1
ip -n cn16m-r-B4 route add 172.16.1.64/30 via 172.16.1.69
ip -n cn16m-r-B4 -6 route add 2001:db8:abce:ff02::/64 via 2001:db8:abce:ff03::1
ip -n cn16m-r-B5 route add 172.16.0.0/25 via 172.16.1.73
ip -n cn16m-r-B5 -6 route add 2001:db8:abce::/64 via 2001:db8:abce:ff04::1
ip -n cn16m-r-B5 route add 172.16.0.128/26 via 172.16.1.73
ip -n cn16m-r-B5 -6 route add 2001:db8:abce:100::/64 via 2001:db8:abce:ff04::1
ip -n cn16m-r-B5 route add 172.16.0.192/26 via 172.16.1.73
ip -n cn16m-r-B5 -6 route add 2001:db8:abce:200::/64 via 2001:db8:abce:ff04::1
ip -n cn16m-r-B5 route add 172.16.1.0/27 via 172.16.1.73
ip -n cn16m-r-B5 -6 route add 2001:db8:abce:300::/64 via 2001:db8:abce:ff04::1
ip -n cn16m-r-B5 route add 172.16.1.32/28 via 172.16.1.73
ip -n cn16m-r-B5 -6 route add 2001:db8:abce:400::/64 via 2001:db8:abce:ff04::1
ip -n cn16m-r-B5 route add 172.16.1.56/30 via 172.16.1.73
ip -n cn16m-r-B5 -6 route add 2001:db8:abce:ff00::/64 via 2001:db8:abce:ff04::1
ip -n cn16m-r-B5 route add 172.16.1.60/30 via 172.16.1.73
ip -n cn16m-r-B5 -6 route add 2001:db8:abce:ff01::/64 via 2001:db8:abce:ff04::1
ip -n cn16m-r-B5 route add 172.16.1.64/30 via 172.16.1.73
ip -n cn16m-r-B5 -6 route add 2001:db8:abce:ff02::/64 via 2001:db8:abce:ff04::1
ip -n cn16m-r-B5 route add 172.16.1.68/30 via 172.16.1.73
ip -n cn16m-r-B5 -6 route add 2001:db8:abce:ff03::/64 via 2001:db8:abce:ff04::1
# Wait for IPv6 Duplicate Address Detection before starting reachability tests.
sleep 2
echo 'Built M with 6 routers. Set LOSS/DELAY before sudo -E ./setup_network.sh'
echo 'To clean up: sudo bash setup_network.sh clean'
