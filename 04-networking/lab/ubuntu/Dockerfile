# The Ubuntu machines of the lab: net-1, net-2, and net-gw.
FROM ubuntu:26.04
ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y --no-install-recommends \
      iproute2 iputils-ping iputils-arping traceroute tcpdump tshark nftables ufw iptables \
      wireguard-tools openssh-server openssh-client bind9-dnsutils curl netcat-openbsd ipcalc \
      dnsmasq vsftpd ftp lftp smbclient chrony swaks openssl ca-certificates sudo less nano \
      python3 procps kmod ndisc6 \
    && rm -rf /var/lib/apt/lists/*
RUN useradd -m -s /bin/bash dara && echo 'dara ALL=(ALL) NOPASSWD:ALL' > /etc/sudoers.d/dara \
    && echo 'dara:lab-only-password' | chpasswd
COPY start.sh /usr/local/bin/start.sh
CMD ["/usr/local/bin/start.sh"]
