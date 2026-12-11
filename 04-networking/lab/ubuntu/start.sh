#!/bin/sh
# Lab start-up. The lab has no route to the internet: Docker's default route is removed, and
# LAB_GATEWAY (net-gw) becomes the default route when it is set.
ip route del default 2>/dev/null
if [ -n "$LAB_GATEWAY" ]; then
    ip route add default via "$LAB_GATEWAY"
fi
mkdir -p /run/sshd
exec sleep infinity
