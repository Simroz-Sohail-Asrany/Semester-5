#!/usr/bin/env bash
set -euo pipefail
if [[ $EUID -ne 0 ]]; then echo 'Run with sudo'; exit 1; fi
# Remove namespaces from a previous run
if [[ ${1:-} == clean ]]; then
  ip netns del cn16l-r-HQ 2>/dev/null || true
  ip netns del cn16l-pc-HQ 2>/dev/null || true
  ip netns del cn16l-r-B1 2>/dev/null || true
  ip netns del cn16l-pc-B1 2>/dev/null || true
  ip netns del cn16l-r-B2 2>/dev/null || true
  ip netns del cn16l-pc-B2 2>/dev/null || true
  ip netns del cn16l-r-B3 2>/dev/null || true
  ip netns del cn16l-pc-B3 2>/dev/null || true
  ip netns del cn16l-r-B4 2>/dev/null || true
  ip netns del cn16l-pc-B4 2>/dev/null || true
  ip netns del cn16l-r-B5 2>/dev/null || true
  ip netns del cn16l-pc-B5 2>/dev/null || true
  ip netns del cn16l-r-B6 2>/dev/null || true
  ip netns del cn16l-pc-B6 2>/dev/null || true
  ip netns del cn16l-r-B7 2>/dev/null || true
  ip netns del cn16l-pc-B7 2>/dev/null || true
  exit 0
fi
ip netns del cn16l-r-HQ 2>/dev/null || true
ip netns add cn16l-r-HQ
ip -n cn16l-r-HQ link set lo up
ip netns del cn16l-pc-HQ 2>/dev/null || true
ip netns add cn16l-pc-HQ
ip -n cn16l-pc-HQ link set lo up
ip link add v0r type veth peer name v0p
ip link set v0r netns cn16l-r-HQ
ip link set v0p netns cn16l-pc-HQ
ip -n cn16l-r-HQ link set v0r up
ip -n cn16l-pc-HQ link set v0p up
ip -n cn16l-r-HQ addr add 10.0.0.1/24 dev v0r
ip -n cn16l-pc-HQ addr add 10.0.0.2/24 dev v0p
ip -n cn16l-r-HQ -6 addr add 2001:db8:abcf::1/64 dev v0r
ip -n cn16l-pc-HQ -6 addr add 2001:db8:abcf::10/64 dev v0p
ip -n cn16l-pc-HQ route add default via 10.0.0.1
ip -n cn16l-pc-HQ -6 route add default via 2001:db8:abcf::1
ip netns exec cn16l-r-HQ sysctl -qw net.ipv4.ip_forward=1
ip netns exec cn16l-r-HQ sysctl -qw net.ipv6.conf.all.forwarding=1
ip netns del cn16l-r-B1 2>/dev/null || true
ip netns add cn16l-r-B1
ip -n cn16l-r-B1 link set lo up
ip netns del cn16l-pc-B1 2>/dev/null || true
ip netns add cn16l-pc-B1
ip -n cn16l-pc-B1 link set lo up
ip link add v1r type veth peer name v1p
ip link set v1r netns cn16l-r-B1
ip link set v1p netns cn16l-pc-B1
ip -n cn16l-r-B1 link set v1r up
ip -n cn16l-pc-B1 link set v1p up
ip -n cn16l-r-B1 addr add 10.0.1.1/25 dev v1r
ip -n cn16l-pc-B1 addr add 10.0.1.2/25 dev v1p
ip -n cn16l-r-B1 -6 addr add 2001:db8:abcf:100::1/64 dev v1r
ip -n cn16l-pc-B1 -6 addr add 2001:db8:abcf:100::10/64 dev v1p
ip -n cn16l-pc-B1 route add default via 10.0.1.1
ip -n cn16l-pc-B1 -6 route add default via 2001:db8:abcf:100::1
ip netns exec cn16l-r-B1 sysctl -qw net.ipv4.ip_forward=1
ip netns exec cn16l-r-B1 sysctl -qw net.ipv6.conf.all.forwarding=1
ip netns del cn16l-r-B2 2>/dev/null || true
ip netns add cn16l-r-B2
ip -n cn16l-r-B2 link set lo up
ip netns del cn16l-pc-B2 2>/dev/null || true
ip netns add cn16l-pc-B2
ip -n cn16l-pc-B2 link set lo up
ip link add v2r type veth peer name v2p
ip link set v2r netns cn16l-r-B2
ip link set v2p netns cn16l-pc-B2
ip -n cn16l-r-B2 link set v2r up
ip -n cn16l-pc-B2 link set v2p up
ip -n cn16l-r-B2 addr add 10.0.1.129/25 dev v2r
ip -n cn16l-pc-B2 addr add 10.0.1.130/25 dev v2p
ip -n cn16l-r-B2 -6 addr add 2001:db8:abcf:200::1/64 dev v2r
ip -n cn16l-pc-B2 -6 addr add 2001:db8:abcf:200::10/64 dev v2p
ip -n cn16l-pc-B2 route add default via 10.0.1.129
ip -n cn16l-pc-B2 -6 route add default via 2001:db8:abcf:200::1
ip netns exec cn16l-r-B2 sysctl -qw net.ipv4.ip_forward=1
ip netns exec cn16l-r-B2 sysctl -qw net.ipv6.conf.all.forwarding=1
ip netns del cn16l-r-B3 2>/dev/null || true
ip netns add cn16l-r-B3
ip -n cn16l-r-B3 link set lo up
ip netns del cn16l-pc-B3 2>/dev/null || true
ip netns add cn16l-pc-B3
ip -n cn16l-pc-B3 link set lo up
ip link add v3r type veth peer name v3p
ip link set v3r netns cn16l-r-B3
ip link set v3p netns cn16l-pc-B3
ip -n cn16l-r-B3 link set v3r up
ip -n cn16l-pc-B3 link set v3p up
ip -n cn16l-r-B3 addr add 10.0.2.1/26 dev v3r
ip -n cn16l-pc-B3 addr add 10.0.2.2/26 dev v3p
ip -n cn16l-r-B3 -6 addr add 2001:db8:abcf:300::1/64 dev v3r
ip -n cn16l-pc-B3 -6 addr add 2001:db8:abcf:300::10/64 dev v3p
ip -n cn16l-pc-B3 route add default via 10.0.2.1
ip -n cn16l-pc-B3 -6 route add default via 2001:db8:abcf:300::1
ip netns exec cn16l-r-B3 sysctl -qw net.ipv4.ip_forward=1
ip netns exec cn16l-r-B3 sysctl -qw net.ipv6.conf.all.forwarding=1
ip netns del cn16l-r-B4 2>/dev/null || true
ip netns add cn16l-r-B4
ip -n cn16l-r-B4 link set lo up
ip netns del cn16l-pc-B4 2>/dev/null || true
ip netns add cn16l-pc-B4
ip -n cn16l-pc-B4 link set lo up
ip link add v4r type veth peer name v4p
ip link set v4r netns cn16l-r-B4
ip link set v4p netns cn16l-pc-B4
ip -n cn16l-r-B4 link set v4r up
ip -n cn16l-pc-B4 link set v4p up
ip -n cn16l-r-B4 addr add 10.0.2.65/26 dev v4r
ip -n cn16l-pc-B4 addr add 10.0.2.66/26 dev v4p
ip -n cn16l-r-B4 -6 addr add 2001:db8:abcf:400::1/64 dev v4r
ip -n cn16l-pc-B4 -6 addr add 2001:db8:abcf:400::10/64 dev v4p
ip -n cn16l-pc-B4 route add default via 10.0.2.65
ip -n cn16l-pc-B4 -6 route add default via 2001:db8:abcf:400::1
ip netns exec cn16l-r-B4 sysctl -qw net.ipv4.ip_forward=1
ip netns exec cn16l-r-B4 sysctl -qw net.ipv6.conf.all.forwarding=1
ip netns del cn16l-r-B5 2>/dev/null || true
ip netns add cn16l-r-B5
ip -n cn16l-r-B5 link set lo up
ip netns del cn16l-pc-B5 2>/dev/null || true
ip netns add cn16l-pc-B5
ip -n cn16l-pc-B5 link set lo up
ip link add v5r type veth peer name v5p
ip link set v5r netns cn16l-r-B5
ip link set v5p netns cn16l-pc-B5
ip -n cn16l-r-B5 link set v5r up
ip -n cn16l-pc-B5 link set v5p up
ip -n cn16l-r-B5 addr add 10.0.2.129/27 dev v5r
ip -n cn16l-pc-B5 addr add 10.0.2.130/27 dev v5p
ip -n cn16l-r-B5 -6 addr add 2001:db8:abcf:500::1/64 dev v5r
ip -n cn16l-pc-B5 -6 addr add 2001:db8:abcf:500::10/64 dev v5p
ip -n cn16l-pc-B5 route add default via 10.0.2.129
ip -n cn16l-pc-B5 -6 route add default via 2001:db8:abcf:500::1
ip netns exec cn16l-r-B5 sysctl -qw net.ipv4.ip_forward=1
ip netns exec cn16l-r-B5 sysctl -qw net.ipv6.conf.all.forwarding=1
ip netns del cn16l-r-B6 2>/dev/null || true
ip netns add cn16l-r-B6
ip -n cn16l-r-B6 link set lo up
ip netns del cn16l-pc-B6 2>/dev/null || true
ip netns add cn16l-pc-B6
ip -n cn16l-pc-B6 link set lo up
ip link add v6r type veth peer name v6p
ip link set v6r netns cn16l-r-B6
ip link set v6p netns cn16l-pc-B6
ip -n cn16l-r-B6 link set v6r up
ip -n cn16l-pc-B6 link set v6p up
ip -n cn16l-r-B6 addr add 10.0.2.161/28 dev v6r
ip -n cn16l-pc-B6 addr add 10.0.2.162/28 dev v6p
ip -n cn16l-r-B6 -6 addr add 2001:db8:abcf:600::1/64 dev v6r
ip -n cn16l-pc-B6 -6 addr add 2001:db8:abcf:600::10/64 dev v6p
ip -n cn16l-pc-B6 route add default via 10.0.2.161
ip -n cn16l-pc-B6 -6 route add default via 2001:db8:abcf:600::1
ip netns exec cn16l-r-B6 sysctl -qw net.ipv4.ip_forward=1
ip netns exec cn16l-r-B6 sysctl -qw net.ipv6.conf.all.forwarding=1
ip netns del cn16l-r-B7 2>/dev/null || true
ip netns add cn16l-r-B7
ip -n cn16l-r-B7 link set lo up
ip netns del cn16l-pc-B7 2>/dev/null || true
ip netns add cn16l-pc-B7
ip -n cn16l-pc-B7 link set lo up
ip link add v7r type veth peer name v7p
ip link set v7r netns cn16l-r-B7
ip link set v7p netns cn16l-pc-B7
ip -n cn16l-r-B7 link set v7r up
ip -n cn16l-pc-B7 link set v7p up
ip -n cn16l-r-B7 addr add 10.0.2.177/29 dev v7r
ip -n cn16l-pc-B7 addr add 10.0.2.178/29 dev v7p
ip -n cn16l-r-B7 -6 addr add 2001:db8:abcf:700::1/64 dev v7r
ip -n cn16l-pc-B7 -6 addr add 2001:db8:abcf:700::10/64 dev v7p
ip -n cn16l-pc-B7 route add default via 10.0.2.177
ip -n cn16l-pc-B7 -6 route add default via 2001:db8:abcf:700::1
ip netns exec cn16l-r-B7 sysctl -qw net.ipv4.ip_forward=1
ip netns exec cn16l-r-B7 sysctl -qw net.ipv6.conf.all.forwarding=1
ip link add w0l type veth peer name w0r
ip link set w0l netns cn16l-r-HQ
ip link set w0r netns cn16l-r-B1
ip -n cn16l-r-HQ link set w0l up
ip -n cn16l-r-B1 link set w0r up
ip -n cn16l-r-HQ addr add 10.0.2.185/30 dev w0l
ip -n cn16l-r-HQ -6 addr add 2001:db8:abcf:ff00::1/64 dev w0l
ip -n cn16l-r-B1 addr add 10.0.2.186/30 dev w0r
ip -n cn16l-r-B1 -6 addr add 2001:db8:abcf:ff00::2/64 dev w0r
ip netns exec cn16l-r-HQ tc qdisc replace dev w0l root netem loss "${LOSS:-0}%" delay "${DELAY:-0}ms"
ip netns exec cn16l-r-B1 tc qdisc replace dev w0r root netem loss "${LOSS:-0}%" delay "${DELAY:-0}ms"
ip link add w1l type veth peer name w1r
ip link set w1l netns cn16l-r-B1
ip link set w1r netns cn16l-r-B2
ip -n cn16l-r-B1 link set w1l up
ip -n cn16l-r-B2 link set w1r up
ip -n cn16l-r-B1 addr add 10.0.2.189/30 dev w1l
ip -n cn16l-r-B1 -6 addr add 2001:db8:abcf:ff01::1/64 dev w1l
ip -n cn16l-r-B2 addr add 10.0.2.190/30 dev w1r
ip -n cn16l-r-B2 -6 addr add 2001:db8:abcf:ff01::2/64 dev w1r
ip netns exec cn16l-r-B1 tc qdisc replace dev w1l root netem loss "${LOSS:-0}%" delay "${DELAY:-0}ms"
ip netns exec cn16l-r-B2 tc qdisc replace dev w1r root netem loss "${LOSS:-0}%" delay "${DELAY:-0}ms"
ip link add w2l type veth peer name w2r
ip link set w2l netns cn16l-r-B2
ip link set w2r netns cn16l-r-B3
ip -n cn16l-r-B2 link set w2l up
ip -n cn16l-r-B3 link set w2r up
ip -n cn16l-r-B2 addr add 10.0.2.193/30 dev w2l
ip -n cn16l-r-B2 -6 addr add 2001:db8:abcf:ff02::1/64 dev w2l
ip -n cn16l-r-B3 addr add 10.0.2.194/30 dev w2r
ip -n cn16l-r-B3 -6 addr add 2001:db8:abcf:ff02::2/64 dev w2r
ip netns exec cn16l-r-B2 tc qdisc replace dev w2l root netem loss "${LOSS:-0}%" delay "${DELAY:-0}ms"
ip netns exec cn16l-r-B3 tc qdisc replace dev w2r root netem loss "${LOSS:-0}%" delay "${DELAY:-0}ms"
ip link add w3l type veth peer name w3r
ip link set w3l netns cn16l-r-B3
ip link set w3r netns cn16l-r-B4
ip -n cn16l-r-B3 link set w3l up
ip -n cn16l-r-B4 link set w3r up
ip -n cn16l-r-B3 addr add 10.0.2.197/30 dev w3l
ip -n cn16l-r-B3 -6 addr add 2001:db8:abcf:ff03::1/64 dev w3l
ip -n cn16l-r-B4 addr add 10.0.2.198/30 dev w3r
ip -n cn16l-r-B4 -6 addr add 2001:db8:abcf:ff03::2/64 dev w3r
ip netns exec cn16l-r-B3 tc qdisc replace dev w3l root netem loss "${LOSS:-0}%" delay "${DELAY:-0}ms"
ip netns exec cn16l-r-B4 tc qdisc replace dev w3r root netem loss "${LOSS:-0}%" delay "${DELAY:-0}ms"
ip link add w4l type veth peer name w4r
ip link set w4l netns cn16l-r-B4
ip link set w4r netns cn16l-r-B5
ip -n cn16l-r-B4 link set w4l up
ip -n cn16l-r-B5 link set w4r up
ip -n cn16l-r-B4 addr add 10.0.2.201/30 dev w4l
ip -n cn16l-r-B4 -6 addr add 2001:db8:abcf:ff04::1/64 dev w4l
ip -n cn16l-r-B5 addr add 10.0.2.202/30 dev w4r
ip -n cn16l-r-B5 -6 addr add 2001:db8:abcf:ff04::2/64 dev w4r
ip netns exec cn16l-r-B4 tc qdisc replace dev w4l root netem loss "${LOSS:-0}%" delay "${DELAY:-0}ms"
ip netns exec cn16l-r-B5 tc qdisc replace dev w4r root netem loss "${LOSS:-0}%" delay "${DELAY:-0}ms"
ip link add w5l type veth peer name w5r
ip link set w5l netns cn16l-r-B5
ip link set w5r netns cn16l-r-B6
ip -n cn16l-r-B5 link set w5l up
ip -n cn16l-r-B6 link set w5r up
ip -n cn16l-r-B5 addr add 10.0.2.205/30 dev w5l
ip -n cn16l-r-B5 -6 addr add 2001:db8:abcf:ff05::1/64 dev w5l
ip -n cn16l-r-B6 addr add 10.0.2.206/30 dev w5r
ip -n cn16l-r-B6 -6 addr add 2001:db8:abcf:ff05::2/64 dev w5r
ip netns exec cn16l-r-B5 tc qdisc replace dev w5l root netem loss "${LOSS:-0}%" delay "${DELAY:-0}ms"
ip netns exec cn16l-r-B6 tc qdisc replace dev w5r root netem loss "${LOSS:-0}%" delay "${DELAY:-0}ms"
ip link add w6l type veth peer name w6r
ip link set w6l netns cn16l-r-B6
ip link set w6r netns cn16l-r-B7
ip -n cn16l-r-B6 link set w6l up
ip -n cn16l-r-B7 link set w6r up
ip -n cn16l-r-B6 addr add 10.0.2.209/30 dev w6l
ip -n cn16l-r-B6 -6 addr add 2001:db8:abcf:ff06::1/64 dev w6l
ip -n cn16l-r-B7 addr add 10.0.2.210/30 dev w6r
ip -n cn16l-r-B7 -6 addr add 2001:db8:abcf:ff06::2/64 dev w6r
ip netns exec cn16l-r-B6 tc qdisc replace dev w6l root netem loss "${LOSS:-0}%" delay "${DELAY:-0}ms"
ip netns exec cn16l-r-B7 tc qdisc replace dev w6r root netem loss "${LOSS:-0}%" delay "${DELAY:-0}ms"
ip -n cn16l-r-HQ route add 10.0.1.0/25 via 10.0.2.186
ip -n cn16l-r-HQ -6 route add 2001:db8:abcf:100::/64 via 2001:db8:abcf:ff00::2
ip -n cn16l-r-HQ route add 10.0.1.128/25 via 10.0.2.186
ip -n cn16l-r-HQ -6 route add 2001:db8:abcf:200::/64 via 2001:db8:abcf:ff00::2
ip -n cn16l-r-HQ route add 10.0.2.0/26 via 10.0.2.186
ip -n cn16l-r-HQ -6 route add 2001:db8:abcf:300::/64 via 2001:db8:abcf:ff00::2
ip -n cn16l-r-HQ route add 10.0.2.64/26 via 10.0.2.186
ip -n cn16l-r-HQ -6 route add 2001:db8:abcf:400::/64 via 2001:db8:abcf:ff00::2
ip -n cn16l-r-HQ route add 10.0.2.128/27 via 10.0.2.186
ip -n cn16l-r-HQ -6 route add 2001:db8:abcf:500::/64 via 2001:db8:abcf:ff00::2
ip -n cn16l-r-HQ route add 10.0.2.160/28 via 10.0.2.186
ip -n cn16l-r-HQ -6 route add 2001:db8:abcf:600::/64 via 2001:db8:abcf:ff00::2
ip -n cn16l-r-HQ route add 10.0.2.176/29 via 10.0.2.186
ip -n cn16l-r-HQ -6 route add 2001:db8:abcf:700::/64 via 2001:db8:abcf:ff00::2
ip -n cn16l-r-HQ route add 10.0.2.188/30 via 10.0.2.186
ip -n cn16l-r-HQ -6 route add 2001:db8:abcf:ff01::/64 via 2001:db8:abcf:ff00::2
ip -n cn16l-r-HQ route add 10.0.2.192/30 via 10.0.2.186
ip -n cn16l-r-HQ -6 route add 2001:db8:abcf:ff02::/64 via 2001:db8:abcf:ff00::2
ip -n cn16l-r-HQ route add 10.0.2.196/30 via 10.0.2.186
ip -n cn16l-r-HQ -6 route add 2001:db8:abcf:ff03::/64 via 2001:db8:abcf:ff00::2
ip -n cn16l-r-HQ route add 10.0.2.200/30 via 10.0.2.186
ip -n cn16l-r-HQ -6 route add 2001:db8:abcf:ff04::/64 via 2001:db8:abcf:ff00::2
ip -n cn16l-r-HQ route add 10.0.2.204/30 via 10.0.2.186
ip -n cn16l-r-HQ -6 route add 2001:db8:abcf:ff05::/64 via 2001:db8:abcf:ff00::2
ip -n cn16l-r-HQ route add 10.0.2.208/30 via 10.0.2.186
ip -n cn16l-r-HQ -6 route add 2001:db8:abcf:ff06::/64 via 2001:db8:abcf:ff00::2
ip -n cn16l-r-B1 route add 10.0.0.0/24 via 10.0.2.185
ip -n cn16l-r-B1 -6 route add 2001:db8:abcf::/64 via 2001:db8:abcf:ff00::1
ip -n cn16l-r-B1 route add 10.0.1.128/25 via 10.0.2.190
ip -n cn16l-r-B1 -6 route add 2001:db8:abcf:200::/64 via 2001:db8:abcf:ff01::2
ip -n cn16l-r-B1 route add 10.0.2.0/26 via 10.0.2.190
ip -n cn16l-r-B1 -6 route add 2001:db8:abcf:300::/64 via 2001:db8:abcf:ff01::2
ip -n cn16l-r-B1 route add 10.0.2.64/26 via 10.0.2.190
ip -n cn16l-r-B1 -6 route add 2001:db8:abcf:400::/64 via 2001:db8:abcf:ff01::2
ip -n cn16l-r-B1 route add 10.0.2.128/27 via 10.0.2.190
ip -n cn16l-r-B1 -6 route add 2001:db8:abcf:500::/64 via 2001:db8:abcf:ff01::2
ip -n cn16l-r-B1 route add 10.0.2.160/28 via 10.0.2.190
ip -n cn16l-r-B1 -6 route add 2001:db8:abcf:600::/64 via 2001:db8:abcf:ff01::2
ip -n cn16l-r-B1 route add 10.0.2.176/29 via 10.0.2.190
ip -n cn16l-r-B1 -6 route add 2001:db8:abcf:700::/64 via 2001:db8:abcf:ff01::2
ip -n cn16l-r-B1 route add 10.0.2.192/30 via 10.0.2.190
ip -n cn16l-r-B1 -6 route add 2001:db8:abcf:ff02::/64 via 2001:db8:abcf:ff01::2
ip -n cn16l-r-B1 route add 10.0.2.196/30 via 10.0.2.190
ip -n cn16l-r-B1 -6 route add 2001:db8:abcf:ff03::/64 via 2001:db8:abcf:ff01::2
ip -n cn16l-r-B1 route add 10.0.2.200/30 via 10.0.2.190
ip -n cn16l-r-B1 -6 route add 2001:db8:abcf:ff04::/64 via 2001:db8:abcf:ff01::2
ip -n cn16l-r-B1 route add 10.0.2.204/30 via 10.0.2.190
ip -n cn16l-r-B1 -6 route add 2001:db8:abcf:ff05::/64 via 2001:db8:abcf:ff01::2
ip -n cn16l-r-B1 route add 10.0.2.208/30 via 10.0.2.190
ip -n cn16l-r-B1 -6 route add 2001:db8:abcf:ff06::/64 via 2001:db8:abcf:ff01::2
ip -n cn16l-r-B2 route add 10.0.0.0/24 via 10.0.2.189
ip -n cn16l-r-B2 -6 route add 2001:db8:abcf::/64 via 2001:db8:abcf:ff01::1
ip -n cn16l-r-B2 route add 10.0.1.0/25 via 10.0.2.189
ip -n cn16l-r-B2 -6 route add 2001:db8:abcf:100::/64 via 2001:db8:abcf:ff01::1
ip -n cn16l-r-B2 route add 10.0.2.0/26 via 10.0.2.194
ip -n cn16l-r-B2 -6 route add 2001:db8:abcf:300::/64 via 2001:db8:abcf:ff02::2
ip -n cn16l-r-B2 route add 10.0.2.64/26 via 10.0.2.194
ip -n cn16l-r-B2 -6 route add 2001:db8:abcf:400::/64 via 2001:db8:abcf:ff02::2
ip -n cn16l-r-B2 route add 10.0.2.128/27 via 10.0.2.194
ip -n cn16l-r-B2 -6 route add 2001:db8:abcf:500::/64 via 2001:db8:abcf:ff02::2
ip -n cn16l-r-B2 route add 10.0.2.160/28 via 10.0.2.194
ip -n cn16l-r-B2 -6 route add 2001:db8:abcf:600::/64 via 2001:db8:abcf:ff02::2
ip -n cn16l-r-B2 route add 10.0.2.176/29 via 10.0.2.194
ip -n cn16l-r-B2 -6 route add 2001:db8:abcf:700::/64 via 2001:db8:abcf:ff02::2
ip -n cn16l-r-B2 route add 10.0.2.184/30 via 10.0.2.189
ip -n cn16l-r-B2 -6 route add 2001:db8:abcf:ff00::/64 via 2001:db8:abcf:ff01::1
ip -n cn16l-r-B2 route add 10.0.2.196/30 via 10.0.2.194
ip -n cn16l-r-B2 -6 route add 2001:db8:abcf:ff03::/64 via 2001:db8:abcf:ff02::2
ip -n cn16l-r-B2 route add 10.0.2.200/30 via 10.0.2.194
ip -n cn16l-r-B2 -6 route add 2001:db8:abcf:ff04::/64 via 2001:db8:abcf:ff02::2
ip -n cn16l-r-B2 route add 10.0.2.204/30 via 10.0.2.194
ip -n cn16l-r-B2 -6 route add 2001:db8:abcf:ff05::/64 via 2001:db8:abcf:ff02::2
ip -n cn16l-r-B2 route add 10.0.2.208/30 via 10.0.2.194
ip -n cn16l-r-B2 -6 route add 2001:db8:abcf:ff06::/64 via 2001:db8:abcf:ff02::2
ip -n cn16l-r-B3 route add 10.0.0.0/24 via 10.0.2.193
ip -n cn16l-r-B3 -6 route add 2001:db8:abcf::/64 via 2001:db8:abcf:ff02::1
ip -n cn16l-r-B3 route add 10.0.1.0/25 via 10.0.2.193
ip -n cn16l-r-B3 -6 route add 2001:db8:abcf:100::/64 via 2001:db8:abcf:ff02::1
ip -n cn16l-r-B3 route add 10.0.1.128/25 via 10.0.2.193
ip -n cn16l-r-B3 -6 route add 2001:db8:abcf:200::/64 via 2001:db8:abcf:ff02::1
ip -n cn16l-r-B3 route add 10.0.2.64/26 via 10.0.2.198
ip -n cn16l-r-B3 -6 route add 2001:db8:abcf:400::/64 via 2001:db8:abcf:ff03::2
ip -n cn16l-r-B3 route add 10.0.2.128/27 via 10.0.2.198
ip -n cn16l-r-B3 -6 route add 2001:db8:abcf:500::/64 via 2001:db8:abcf:ff03::2
ip -n cn16l-r-B3 route add 10.0.2.160/28 via 10.0.2.198
ip -n cn16l-r-B3 -6 route add 2001:db8:abcf:600::/64 via 2001:db8:abcf:ff03::2
ip -n cn16l-r-B3 route add 10.0.2.176/29 via 10.0.2.198
ip -n cn16l-r-B3 -6 route add 2001:db8:abcf:700::/64 via 2001:db8:abcf:ff03::2
ip -n cn16l-r-B3 route add 10.0.2.184/30 via 10.0.2.193
ip -n cn16l-r-B3 -6 route add 2001:db8:abcf:ff00::/64 via 2001:db8:abcf:ff02::1
ip -n cn16l-r-B3 route add 10.0.2.188/30 via 10.0.2.193
ip -n cn16l-r-B3 -6 route add 2001:db8:abcf:ff01::/64 via 2001:db8:abcf:ff02::1
ip -n cn16l-r-B3 route add 10.0.2.200/30 via 10.0.2.198
ip -n cn16l-r-B3 -6 route add 2001:db8:abcf:ff04::/64 via 2001:db8:abcf:ff03::2
ip -n cn16l-r-B3 route add 10.0.2.204/30 via 10.0.2.198
ip -n cn16l-r-B3 -6 route add 2001:db8:abcf:ff05::/64 via 2001:db8:abcf:ff03::2
ip -n cn16l-r-B3 route add 10.0.2.208/30 via 10.0.2.198
ip -n cn16l-r-B3 -6 route add 2001:db8:abcf:ff06::/64 via 2001:db8:abcf:ff03::2
ip -n cn16l-r-B4 route add 10.0.0.0/24 via 10.0.2.197
ip -n cn16l-r-B4 -6 route add 2001:db8:abcf::/64 via 2001:db8:abcf:ff03::1
ip -n cn16l-r-B4 route add 10.0.1.0/25 via 10.0.2.197
ip -n cn16l-r-B4 -6 route add 2001:db8:abcf:100::/64 via 2001:db8:abcf:ff03::1
ip -n cn16l-r-B4 route add 10.0.1.128/25 via 10.0.2.197
ip -n cn16l-r-B4 -6 route add 2001:db8:abcf:200::/64 via 2001:db8:abcf:ff03::1
ip -n cn16l-r-B4 route add 10.0.2.0/26 via 10.0.2.197
ip -n cn16l-r-B4 -6 route add 2001:db8:abcf:300::/64 via 2001:db8:abcf:ff03::1
ip -n cn16l-r-B4 route add 10.0.2.128/27 via 10.0.2.202
ip -n cn16l-r-B4 -6 route add 2001:db8:abcf:500::/64 via 2001:db8:abcf:ff04::2
ip -n cn16l-r-B4 route add 10.0.2.160/28 via 10.0.2.202
ip -n cn16l-r-B4 -6 route add 2001:db8:abcf:600::/64 via 2001:db8:abcf:ff04::2
ip -n cn16l-r-B4 route add 10.0.2.176/29 via 10.0.2.202
ip -n cn16l-r-B4 -6 route add 2001:db8:abcf:700::/64 via 2001:db8:abcf:ff04::2
ip -n cn16l-r-B4 route add 10.0.2.184/30 via 10.0.2.197
ip -n cn16l-r-B4 -6 route add 2001:db8:abcf:ff00::/64 via 2001:db8:abcf:ff03::1
ip -n cn16l-r-B4 route add 10.0.2.188/30 via 10.0.2.197
ip -n cn16l-r-B4 -6 route add 2001:db8:abcf:ff01::/64 via 2001:db8:abcf:ff03::1
ip -n cn16l-r-B4 route add 10.0.2.192/30 via 10.0.2.197
ip -n cn16l-r-B4 -6 route add 2001:db8:abcf:ff02::/64 via 2001:db8:abcf:ff03::1
ip -n cn16l-r-B4 route add 10.0.2.204/30 via 10.0.2.202
ip -n cn16l-r-B4 -6 route add 2001:db8:abcf:ff05::/64 via 2001:db8:abcf:ff04::2
ip -n cn16l-r-B4 route add 10.0.2.208/30 via 10.0.2.202
ip -n cn16l-r-B4 -6 route add 2001:db8:abcf:ff06::/64 via 2001:db8:abcf:ff04::2
ip -n cn16l-r-B5 route add 10.0.0.0/24 via 10.0.2.201
ip -n cn16l-r-B5 -6 route add 2001:db8:abcf::/64 via 2001:db8:abcf:ff04::1
ip -n cn16l-r-B5 route add 10.0.1.0/25 via 10.0.2.201
ip -n cn16l-r-B5 -6 route add 2001:db8:abcf:100::/64 via 2001:db8:abcf:ff04::1
ip -n cn16l-r-B5 route add 10.0.1.128/25 via 10.0.2.201
ip -n cn16l-r-B5 -6 route add 2001:db8:abcf:200::/64 via 2001:db8:abcf:ff04::1
ip -n cn16l-r-B5 route add 10.0.2.0/26 via 10.0.2.201
ip -n cn16l-r-B5 -6 route add 2001:db8:abcf:300::/64 via 2001:db8:abcf:ff04::1
ip -n cn16l-r-B5 route add 10.0.2.64/26 via 10.0.2.201
ip -n cn16l-r-B5 -6 route add 2001:db8:abcf:400::/64 via 2001:db8:abcf:ff04::1
ip -n cn16l-r-B5 route add 10.0.2.160/28 via 10.0.2.206
ip -n cn16l-r-B5 -6 route add 2001:db8:abcf:600::/64 via 2001:db8:abcf:ff05::2
ip -n cn16l-r-B5 route add 10.0.2.176/29 via 10.0.2.206
ip -n cn16l-r-B5 -6 route add 2001:db8:abcf:700::/64 via 2001:db8:abcf:ff05::2
ip -n cn16l-r-B5 route add 10.0.2.184/30 via 10.0.2.201
ip -n cn16l-r-B5 -6 route add 2001:db8:abcf:ff00::/64 via 2001:db8:abcf:ff04::1
ip -n cn16l-r-B5 route add 10.0.2.188/30 via 10.0.2.201
ip -n cn16l-r-B5 -6 route add 2001:db8:abcf:ff01::/64 via 2001:db8:abcf:ff04::1
ip -n cn16l-r-B5 route add 10.0.2.192/30 via 10.0.2.201
ip -n cn16l-r-B5 -6 route add 2001:db8:abcf:ff02::/64 via 2001:db8:abcf:ff04::1
ip -n cn16l-r-B5 route add 10.0.2.196/30 via 10.0.2.201
ip -n cn16l-r-B5 -6 route add 2001:db8:abcf:ff03::/64 via 2001:db8:abcf:ff04::1
ip -n cn16l-r-B5 route add 10.0.2.208/30 via 10.0.2.206
ip -n cn16l-r-B5 -6 route add 2001:db8:abcf:ff06::/64 via 2001:db8:abcf:ff05::2
ip -n cn16l-r-B6 route add 10.0.0.0/24 via 10.0.2.205
ip -n cn16l-r-B6 -6 route add 2001:db8:abcf::/64 via 2001:db8:abcf:ff05::1
ip -n cn16l-r-B6 route add 10.0.1.0/25 via 10.0.2.205
ip -n cn16l-r-B6 -6 route add 2001:db8:abcf:100::/64 via 2001:db8:abcf:ff05::1
ip -n cn16l-r-B6 route add 10.0.1.128/25 via 10.0.2.205
ip -n cn16l-r-B6 -6 route add 2001:db8:abcf:200::/64 via 2001:db8:abcf:ff05::1
ip -n cn16l-r-B6 route add 10.0.2.0/26 via 10.0.2.205
ip -n cn16l-r-B6 -6 route add 2001:db8:abcf:300::/64 via 2001:db8:abcf:ff05::1
ip -n cn16l-r-B6 route add 10.0.2.64/26 via 10.0.2.205
ip -n cn16l-r-B6 -6 route add 2001:db8:abcf:400::/64 via 2001:db8:abcf:ff05::1
ip -n cn16l-r-B6 route add 10.0.2.128/27 via 10.0.2.205
ip -n cn16l-r-B6 -6 route add 2001:db8:abcf:500::/64 via 2001:db8:abcf:ff05::1
ip -n cn16l-r-B6 route add 10.0.2.176/29 via 10.0.2.210
ip -n cn16l-r-B6 -6 route add 2001:db8:abcf:700::/64 via 2001:db8:abcf:ff06::2
ip -n cn16l-r-B6 route add 10.0.2.184/30 via 10.0.2.205
ip -n cn16l-r-B6 -6 route add 2001:db8:abcf:ff00::/64 via 2001:db8:abcf:ff05::1
ip -n cn16l-r-B6 route add 10.0.2.188/30 via 10.0.2.205
ip -n cn16l-r-B6 -6 route add 2001:db8:abcf:ff01::/64 via 2001:db8:abcf:ff05::1
ip -n cn16l-r-B6 route add 10.0.2.192/30 via 10.0.2.205
ip -n cn16l-r-B6 -6 route add 2001:db8:abcf:ff02::/64 via 2001:db8:abcf:ff05::1
ip -n cn16l-r-B6 route add 10.0.2.196/30 via 10.0.2.205
ip -n cn16l-r-B6 -6 route add 2001:db8:abcf:ff03::/64 via 2001:db8:abcf:ff05::1
ip -n cn16l-r-B6 route add 10.0.2.200/30 via 10.0.2.205
ip -n cn16l-r-B6 -6 route add 2001:db8:abcf:ff04::/64 via 2001:db8:abcf:ff05::1
ip -n cn16l-r-B7 route add 10.0.0.0/24 via 10.0.2.209
ip -n cn16l-r-B7 -6 route add 2001:db8:abcf::/64 via 2001:db8:abcf:ff06::1
ip -n cn16l-r-B7 route add 10.0.1.0/25 via 10.0.2.209
ip -n cn16l-r-B7 -6 route add 2001:db8:abcf:100::/64 via 2001:db8:abcf:ff06::1
ip -n cn16l-r-B7 route add 10.0.1.128/25 via 10.0.2.209
ip -n cn16l-r-B7 -6 route add 2001:db8:abcf:200::/64 via 2001:db8:abcf:ff06::1
ip -n cn16l-r-B7 route add 10.0.2.0/26 via 10.0.2.209
ip -n cn16l-r-B7 -6 route add 2001:db8:abcf:300::/64 via 2001:db8:abcf:ff06::1
ip -n cn16l-r-B7 route add 10.0.2.64/26 via 10.0.2.209
ip -n cn16l-r-B7 -6 route add 2001:db8:abcf:400::/64 via 2001:db8:abcf:ff06::1
ip -n cn16l-r-B7 route add 10.0.2.128/27 via 10.0.2.209
ip -n cn16l-r-B7 -6 route add 2001:db8:abcf:500::/64 via 2001:db8:abcf:ff06::1
ip -n cn16l-r-B7 route add 10.0.2.160/28 via 10.0.2.209
ip -n cn16l-r-B7 -6 route add 2001:db8:abcf:600::/64 via 2001:db8:abcf:ff06::1
ip -n cn16l-r-B7 route add 10.0.2.184/30 via 10.0.2.209
ip -n cn16l-r-B7 -6 route add 2001:db8:abcf:ff00::/64 via 2001:db8:abcf:ff06::1
ip -n cn16l-r-B7 route add 10.0.2.188/30 via 10.0.2.209
ip -n cn16l-r-B7 -6 route add 2001:db8:abcf:ff01::/64 via 2001:db8:abcf:ff06::1
ip -n cn16l-r-B7 route add 10.0.2.192/30 via 10.0.2.209
ip -n cn16l-r-B7 -6 route add 2001:db8:abcf:ff02::/64 via 2001:db8:abcf:ff06::1
ip -n cn16l-r-B7 route add 10.0.2.196/30 via 10.0.2.209
ip -n cn16l-r-B7 -6 route add 2001:db8:abcf:ff03::/64 via 2001:db8:abcf:ff06::1
ip -n cn16l-r-B7 route add 10.0.2.200/30 via 10.0.2.209
ip -n cn16l-r-B7 -6 route add 2001:db8:abcf:ff04::/64 via 2001:db8:abcf:ff06::1
ip -n cn16l-r-B7 route add 10.0.2.204/30 via 10.0.2.209
ip -n cn16l-r-B7 -6 route add 2001:db8:abcf:ff05::/64 via 2001:db8:abcf:ff06::1
# Wait for IPv6 Duplicate Address Detection before starting reachability tests.
sleep 2
echo 'Built L with 8 routers. Set LOSS/DELAY before sudo -E ./setup_network.sh'
echo 'To clean up: sudo bash setup_network.sh clean'
