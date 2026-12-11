# The attacker machine of the lab: kali.
FROM kalilinux/kali-rolling:latest
ENV DEBIAN_FRONTEND=noninteractive
# kali.download is Kali's CDN: the http.kali.org redirector can pick a mirror that does not answer.
RUN sed -i "s|http://http.kali.org/kali/|http://kali.download/kali/|" /etc/apt/sources.list.d/*.sources \
    && echo 'Acquire::Retries "5";' > /etc/apt/apt.conf.d/80retries
RUN apt-get update && apt-get install -y --no-install-recommends \
      iproute2 iputils-ping iputils-arping tcpdump tshark dsniff nmap bind9-dnsutils curl \
      netcat-openbsd openssh-client proxychains4 sudo less python3 procps \
    && rm -rf /var/lib/apt/lists/*
RUN useradd -m -s /bin/bash dara && echo 'dara ALL=(ALL) NOPASSWD:ALL' > /etc/sudoers.d/dara
CMD ["sleep", "infinity"]
