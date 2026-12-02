
for i in $(seq 1 10); do curl -s https://api.ipify.org; echo; sleep 2; done

az postgres flexible-server firewall-rule create \
  --resource-group RG_FoundaryTutorial \
  --server-name investor-intelligence-db \
  --name allow-home-ip-1 \
  --start-ip-address 182.191.156.63 \
  --end-ip-address 182.191.156.63

az postgres flexible-server firewall-rule create \
  --resource-group RG_FoundaryTutorial \
  --server-name investor-intelligence-db \
  --name allow-home-ip-2 \
  --start-ip-address 182.191.145.255 \
  --end-ip-address 182.191.145.255