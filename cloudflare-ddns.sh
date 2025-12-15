#!/usr/bin/env bash
set -e

CF_API_TOKEN="LsPJ0m2z7qS8ywcXOJOQk6CufPzVtwicPg4ub2xc"
CF_ZONE_ID="c3b42ed6e9d8a2b8b86bc2b3c1283bd7"

# The full domain you want to update
RECORDS=(
  "api.aamitai.com"
  "aamitai.com"              # @ (root)
  "server.aamitai.com"
  "n8n.server.aamitai.com"
)

# Get current public IP
IP=$(curl -s https://api.ipify.org)
if [[ -z "$IP" ]]; then
  echo "Failed to detect public IP"
  exit 1
fi

for CF_RECORD_NAME in "${RECORDS[@]}"; do
  echo "-----"
  echo "Processing ${CF_RECORD_NAME}"

  RECORD=$(curl -s -X GET \
    "https://api.cloudflare.com/client/v4/zones/${CF_ZONE_ID}/dns_records?type=A&name=${CF_RECORD_NAME}" \
    -H "Authorization: Bearer ${CF_API_TOKEN}" \
    -H "Content-Type: application/json")

  SUCCESS=$(echo "$RECORD" | jq -r '.success')

  if [[ "$SUCCESS" != "true" ]]; then
    echo "Cloudflare error for ${CF_RECORD_NAME}: $RECORD"
    continue
  fi

  COUNT=$(echo "$RECORD" | jq -r '.result | length')

  if [[ "$COUNT" -eq 0 ]]; then
    echo "Record not found — creating..."
    CREATE=$(curl -s -X POST \
      "https://api.cloudflare.com/client/v4/zones/${CF_ZONE_ID}/dns_records" \
      -H "Authorization: Bearer ${CF_API_TOKEN}" \
      -H "Content-Type: application/json" \
      --data "{\"type\":\"A\",\"name\":\"${CF_RECORD_NAME}\",\"content\":\"${IP}\",\"ttl\":600,\"proxied\":false}")

    echo "Create response: $CREATE"
    continue
  fi

  RECORD_ID=$(echo "$RECORD" | jq -r '.result[0].id')
  CURRENT_IP=$(echo "$RECORD" | jq -r '.result[0].content')

  if [[ "$CURRENT_IP" == "$IP" ]]; then
    echo "${CF_RECORD_NAME}: IP unchanged ($IP)."
    continue
  fi

  echo "Updating ${CF_RECORD_NAME}: ${CURRENT_IP} → ${IP}"

  UPDATE=$(curl -s -X PUT \
    "https://api.cloudflare.com/client/v4/zones/${CF_ZONE_ID}/dns_records/${RECORD_ID}" \
    -H "Authorization: Bearer ${CF_API_TOKEN}" \
    -H "Content-Type: application/json" \
    --data "{\"type\":\"A\",\"name\":\"${CF_RECORD_NAME}\",\"content\":\"${IP}\",\"ttl\":600,\"proxied\":false}")

  echo "Update response: $UPDATE"
done