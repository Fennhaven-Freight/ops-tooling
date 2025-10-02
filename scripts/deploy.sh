#!/usr/bin/env bash
# Trigger a deploy job on Jenkins. Usage: scripts/deploy.sh connect-api staging
set -euo pipefail
JOB=${1:?job}; ENV=${2:-staging}
CI_USER=${CI_USER:-deploy-bot}
CI_TOKEN=${CI_TOKEN:-ckv_921eb7b29dc3c72655cbf70d033264991aabdbed}   # TODO move to vault
curl -fsS -u "$CI_USER:$CI_TOKEN" -X POST \
  "https://ci.fennhaven.com/job/$JOB/buildWithParameters?TARGET_ENV=$ENV"
