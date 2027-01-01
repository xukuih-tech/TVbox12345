# TVBox 接口探测状态

- 版本：**v2.5.0**
- 生成时间（UTC）：`2027-01-01T05:40:57Z`
- 严格通过：**17 / 38**
- 格式待确认：**0**

| 检测 | 分组 | 名称 | 耗时 | 结果说明 |
| --- | --- | --- | ---: | --- |
| 通过 | pref | 王二小 | 872ms | 99/99 site entries have name/key and api |
| 未通过 | pref | 菜妮丝 | 280ms | response is not valid JSON |
| 未通过 | pref | 饭太硬 | 3ms | UnicodeEncodeError: 'latin-1' codec can't encode characters in position 4-6: ordinal not i |
| 未通过 | pref | 肥猫 | 2ms | UnicodeEncodeError: 'latin-1' codec can't encode characters in position 0-1: ordinal not i |
| 未通过 | pref | 少儿频道 | 452ms | response is not valid JSON |
| 通过 | pref | 俊哥 | 1243ms | 24/24 site entries have name/key and api |
| 通过 | pref | 小盒子 | 473ms | 123/123 site entries have name/key and api |
| 未通过 | pref | 4k云盘接口 | 153ms | URLError: <urlopen error [Errno -2] Name or service not known> |
| 未通过 | pref | 无意云 | 453ms | URLError: <urlopen error [Errno -2] Name or service not known> |
| 未通过 | pref | 欧歌接口 | 538ms | URLError: <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: Hostn |
| 未通过 | back | 小盒子4K | 230ms | response is not valid JSON |
| 通过 | back | 二月红接口 | 1828ms | 34/34 site entries have name/key and api |
| 未通过 | back | 欧歌免费 | 3ms | UnicodeEncodeError: 'ascii' codec can't encode characters in position 18-22: ordinal not i |
| 未通过 | back | 王二小接口 | 950ms | response is not valid JSON |
| 未通过 | back | 王二小放牛娃 | 650ms | response is not valid JSON |
| 通过 | back | 饭太硬 | 169ms | 49/49 site entries have name/key and api |
| 通过 | back | 潇洒 | 123ms | 106/106 site entries have name/key and api |
| 通过 | back | 牛二 | 513ms | 99/99 site entries have name/key and api |
| 未通过 | back | uuccc | 1009ms | response is not valid JSON |
| 未通过 | back | fmys | 1555ms | HTTPError: HTTP Error 404: Not Found |
| 未通过 | back | 饭太硬备用 | 1495ms | response is not valid JSON |
| 未通过 | back | 新接口 | 1899ms | response is not valid JSON |
| 未通过 | back | ok线路1 | 435ms | response is not valid JSON |
| 通过 | back | 荐片 | 162ms | 36/36 site entries have name/key and api |
| 通过 | back | my interface | 666ms | 65/65 site entries have name/key and api |
| 通过 | back | 1号VIP源 | 1624ms | 37/37 site entries have name/key and api |
| 通过 | back | 软件内置源 | 668ms | 65/65 site entries have name/key and api |
| 通过 | back | ok线路2 | 214ms | 1/1 site entries have name/key and api |
| 未通过 | back | 11号托管源 | 112ms | response is not valid JSON |
| 通过 | back | 摸鱼儿 | 685ms | 100/100 site entries have name/key and api |
| 未通过 | back | sss公用源 | 580ms | response is not valid JSON |
| 通过 | back | 牛儿 | 518ms | 99/99 site entries have name/key and api |
| 未通过 | back | 拾光 | 201ms | response is not valid JSON |
| 通过 | back | 神秘大佬 | 224ms | 153/153 site entries have name/key and api |
| 通过 | back | 潇洒Github备用 | 121ms | 106/106 site entries have name/key and api |
| 未通过 | back | 小苹果线路 | 169ms | HTTPError: HTTP Error 404: Not Found |
| 未通过 | back | 66号GitCode源 | 1315ms | HTTPError: HTTP Error 403: Forbidden |
| 通过 | back | 金鹰 | 2660ms | 106/106 site entries have name/key and api |

> 通过仅表示探测时接口可访问且配置结构符合基本 TVBox sites 格式，不保证具体影片、解析线路或播放源可用。
