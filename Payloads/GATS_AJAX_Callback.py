import requests
from bs4 import BeautifulSoup

session = requests.Session()

GATS_URL = "https://gats.pjm-eis.com/gats2/PublicReports/RenewableGeneratorsRegisteredinGATS"
TIMEOUT = 60

response = session.get(GATS_URL,timeout=TIMEOUT)

soup = BeautifulSoup(response.text,'html.parser')

grid_view = soup.find_all('input', {'type':'hidden'})

print(grid_view)

# headers = {
#     'referer': 'https://gats.pjm-eis.com/gats2/PublicReports/RenewableGeneratorsRegisteredinGATS',
#     'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/159.0.0.0 Safari/537.36',
#     'x-requested-with': 'XMLHttpRequest',
#     # 'cookie': 'ASP.NET_SessionId=1k2tepbkyo3hvy2oedqief31; SessionStart=12/14/2026 2:40:17 AM; LastController=Menu/Index; LastControllerTime=12/14/2026 2:40:29 AM',
# }

# data = {
#     'DXCallbackName': 'GridView',
#     '__DXCallbackArgument': 'c0:KV|2;[];CT|2;{};CR|18;{"ctrlWidth":2700};GB|20;12|PAGERONCLICK3|PN1;',
#     'GridView': '{&quot;resizingState&quot;:&quot;{\\&quot;ctrlWidth\\&quot;:2700}&quot;,&quot;keys&quot;:[],&quot;callbackState&quot;:&quot;sRLxHDgJMnSEk0vyVxmE+OriuIHShjG7An/ycpv8ptAa62NKEG+NJ4hghJpCqCngqCkbD711W79DI9JBDN0By9VJLf5hwqQALSY1fGJ244TK/S6R6/5NiD7A4WdbJzZ9JNWW9BbAv8E3Rqqm0i9qVafiREGpShznCemY1Qb7dB46G3hdsPGLGYyAijzWiKdRCKe1moCXdud+Oa6iSmbGtHGzupnsp5oqn7VAOJo5IDiv/QJ2HJGRD0OZhKHlbmZTsD3l8I+2I13lLHQK4Ny4Qn+c+nwddnqFYx+rkJYI6K44QVKNjMkLKh/CT+6v8edAjcj96g4LUEwtioaWHUsh5EoOZGd/qxCMjQhB5PMfEbIHi6ezpRiPPq+3l8aIUh/Nc+Qyda2emmzGN9tG5xNneK3xfCSxh5il2qkF27YOaqzMtNw4RkJDkU4/CKo2JES4T8q+Zddvm0c2g+rRtVrLtpbwrbJkdoqu7C6tibJ7yDa7OJBmQMGuZ4Udy4+xSkYKcFjUE29WSUvVt5DoqEIQtRtqZ2x3S2ngnFQU5JIX/8Nyk48xFzuYUtPlpTVpmTZL3irzNs9hCBgL8b87Me4K27ZBZNLvpPe4YPAuaeUhlYm63KycikpVi3H03Eod4tNsQ9V8p20EenN4TliTvkPWY/anzUk/cg8MFk28G+FArjskO94MVvdJV/0mupEpTH/CSRL6bsIRUSnqVJ7R73ejvyK/XkfgpZ71jyjtOqFSLkI/5V66/rocWxhOgsM6Y/dPZpFaMXr0rNK7EjaOkOL39W3xcMX1tXmAVMMzI+UrNUBVsyx+kxXP63ullx8Mi+aProPFGz3dF2DXrr9jw0Ys3QaC85HdWVvxTyyzSNSZizRn9MZpN9pmY8r9fOcPx9FSSHxdTLtp5s3aRGsfa+RTYjBZE4++GoQLvhuCh786nz1Ce3ROHwCWfHrer/NmKWXlPyu4YtSFV5DTgOsGaeILoOtKpmPi6FYAuLLTpauCjRro0G6BVK/XUPHUhdVEiuZMh5BTW7pVUbs9dcMdqKfE56EpD6ido2B1oA1Olq4EtLoYUZQYV+r8MH/uMqwkuQTyPsb9EIQXojxsy1gtaMVqbhAobamskrMHG/ExVkVo+p6V6Dt5YWIOvka+jAs3oHrd&quot;,&quot;groupLevelState&quot;:{},&quot;selection&quot;:&quot;&quot;,&quot;toolbar&quot;:&quot;{}&quot;}',
#     'GridView$custwindowState': '{&quot;windowsState&quot;:&quot;0:0:-1:0:0:0:-10000:-10000:1:0:0:0&quot;}',
#     'GridView$DXPagerBottom$PSP': '{&quot;selectedItemIndexPath&quot;:&quot;2&quot;,&quot;checkedState&quot;:&quot;&quot;}',
#     'DXMVCEditorsValues': '{}',
# }

# response = session.post(
#     'https://gats.pjm-eis.com/GATS2/PublicReports/RenewableGeneratorsRegisteredInGATS/GridViewPartial',
#     headers=headers,
#     data=data,
# )

# print(response.text)