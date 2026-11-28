#!/bin/bash
# Jalankan SEKALI di web terminal OpenShift: bash openshift/setup/buat-secret.sh
# Password diketik saat diminta, tidak disimpan di Git.
set -e
minta() {
  local v=""
  while [ ${#v} -lt 8 ]; do
    read -rsp "$1 (min. 8 karakter): " v
    echo >&2
  done
  printf '%s' "$v"
}

DB_PASSWORD=$(minta "Password database")
read -rp "Email admin aplikasi: " ADMIN_EMAIL
ADMIN_PASSWORD=$(minta "Password admin aplikasi")
GRAFANA_PASSWORD=$(minta "Password Grafana")
SECRET_KEY=$(head -c 32 /dev/urandom | od -An -tx1 | tr -d ' \n')

oc create secret generic gedungku-secret \
  --from-literal=DB_NAME=gedungku \
  --from-literal=DB_USER=gedungku \
  --from-literal=DB_PASSWORD="$DB_PASSWORD" \
  --from-literal=SECRET_KEY="$SECRET_KEY" \
  --from-literal=ADMIN_EMAIL="$ADMIN_EMAIL" \
  --from-literal=ADMIN_PASSWORD="$ADMIN_PASSWORD"
oc create secret generic grafana-secret --from-literal=password="$GRAFANA_PASSWORD"
echo "Secret berhasil dibuat."
