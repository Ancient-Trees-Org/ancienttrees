import json, urllib.request, urllib.parse
urls = {
 "dor": "https://services-eu1.arcgis.com/qONmLUR87PipcM5W/arcgis/rest/services/LRMB_v2024_openbaar/FeatureServer/1/query?where=nr%3D1680268&outFields=*&f=json&outSR=4326",
 "ame": "https://services-eu1.arcgis.com/qONmLUR87PipcM5W/arcgis/rest/services/LRMB_v2024_openbaar/FeatureServer/1/query?where=nr%3D1678833&outFields=*&f=json&outSR=4326",
 "sea": "https://services.arcgis.com/ZOyb2t4B0UYuYNYH/arcgis/rest/services/SDOT_Trees_CDL/FeatureServer/0/query?where=UNITID%3D%27TRE-1065177%27&outFields=*&f=json&outSR=4326",
}
for k, u in urls.items():
    d = json.load(urllib.request.urlopen(u, timeout=20))
    for f in d["features"]:
        print(k, f["geometry"], {a: b for a, b in f["attributes"].items() if b not in (None, "")})
