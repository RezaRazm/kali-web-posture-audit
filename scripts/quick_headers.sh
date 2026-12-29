#!/usr/bin/env bash
set -euo pipefail

# Lightweight Bash security header check for Kali Linux and Linux terminals.
# Author: Reza Razm (https://rezarazm.com/)

if [[ $# -lt 1 ]]; then
  echo "Usage: $0 <domain> [domain ...]" >&2
  exit 1
fi

for host in "$@"; do
  headers=$(curl -sSI --max-time 10 "https://${host#https://}" || true)
  status=$(printf '%s\n' "$headers" | awk 'NR==1{print $2}')
  hsts=$(printf '%s\n' "$headers" | grep -i '^strict-transport-security:' | head -n 1 | tr -d '\r' || true)
  xcto=$(printf '%s\n' "$headers" | grep -i '^x-content-type-options:' | head -n 1 | tr -d '\r' || true)
  xfo=$(printf '%s\n' "$headers" | grep -i '^x-frame-options:' | head -n 1 | tr -d '\r' || true)
  printf "%-26s HTTP %-4s | %s | %s | %s\n" \
    "$host" \
    "${status:-ERR}" \
    "${hsts:-hsts:missing}" \
    "${xcto:-nosniff:missing}" \
    "${xfo:-xfo:missing}"
done
