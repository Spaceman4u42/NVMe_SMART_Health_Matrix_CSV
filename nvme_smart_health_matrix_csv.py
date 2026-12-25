import os,json
print(json.dumps(dict(tool='NVMe_SMART_Health_Matrix_CSV',load=os.getloadavg())))
