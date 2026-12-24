#!/bin/bash
set -eu

DISK_THRESHOLD=80
CURRENT_DATE=$(date "+%Y-%m-%d %H-%M-%S")
HOST_NAME=$(hostname)

DISK_USAGE=$(df -P / | tail -n 1 | awk '{print $5}' | tr -d '%')

echo "[$CURRENT_DATE] checking server: $HOST_NAME"
echo "Root disk usage: ${DISK_USAGE}% (Limit: ${DISK_THRESHOLD})"

if [ "$DISK_USAGE" -ge "$DISK_THRESHOLD" ]; then
  echo "ALERT: Disk usage exceeded ${DISK_THRESHOLD}% !"
  exit 1
else 
  echo "Ok: Server disk is healthy"
  echo "--- Memory Status ---"
  free -h
  exit 0
fi