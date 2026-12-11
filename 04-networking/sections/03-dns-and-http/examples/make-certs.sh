# Build a lab Certificate Authority and a server certificate for acme.example, signed by it.
set -e; cd /tmp
openssl req -x509 -newkey rsa:2048 -nodes -keyout ca.key -out ca.crt \
  -subj "/O=Acme Lab/CN=Acme Lab Root CA" -days 3650 2>/dev/null
openssl req -newkey rsa:2048 -nodes -keyout srv.key -out srv.csr \
  -subj "/O=Acme Lab/CN=acme.example" 2>/dev/null
openssl x509 -req -in srv.csr -CA ca.crt -CAkey ca.key -CAcreateserial -out srv.crt \
  -days 365 -extfile <(printf "subjectAltName=DNS:acme.example") 2>/dev/null
cat srv.crt ca.crt > chain.crt
