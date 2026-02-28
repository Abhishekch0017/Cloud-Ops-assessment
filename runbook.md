# Ops Runbook — Skynet Ops Audit Service

## Service Down / Health Check Failing
1. Check container status:
   docker ps
2. Check logs:
   docker logs <container_id>
3. Restart container:
   docker restart <container_id>

## Latency Spike
- Check /metrics-demo endpoint
- Review logs for slow requests
- Check DB size and query load
- Restart service if needed

## Sudden Cost Spike
- Check cloud billing dashboard
- Verify logs retention settings
- Ensure non-prod instances are stopped
- Check for excessive traffic

## DB/Storage Issues
- Verify events.db exists
- Check disk space
- Restart service
- Restore backup if needed

## Bad Deployment / Rollback
- Roll back to previous Docker image
- Redeploy last working build

## Accidental Public Exposure
- Restrict inbound access
- Disable public access temporarily
- Review firewall/security group rules