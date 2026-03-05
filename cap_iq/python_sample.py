import requests,json
from requests.auth import HTTPBasicAuth
 
endpoint_url = "https://api-ciq.marketintelligence.spglobal.com/gdsapi/rest/v3/clientservice.json"
 
req_array=[{"function":"GDSP","identifier":"IBM:NYSE","mnemonic":"IQ_TOTAL_REV", "properties":{"PeriodType":"IQ_FY"}},
 {"function":"GDSHE","identifier":"IBM:NYSE","mnemonic":"IQ_EBITDA", "properties":{"PeriodType":"IQ_FY-4","restatementTypeId":"LC"}},
 {"function": "GDST", "identifier": "IBM:NYSE", "mnemonic": "IQ_MARKETCAP","properties":{"frequency":"Monthly","startDate":"01/01/2018"}}]
 
req = {"inputRequests":req_array}
 
response = requests.post(endpoint_url,
 headers={'Content-Type': 'application/json'},
 data=json.dumps(req),
 auth=HTTPBasicAuth(<Insert API username>,<Insert API password>),
 verify=True)
print(response.text)
 