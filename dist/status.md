# TVBox 接口探测状态

- 版本：**v2.5.0**
- 生成时间（UTC）：`2026-12-12T13:54:26Z`
- 严格通过：**14 / 38**
- 格式待确认：**0**

| 检测 | 分组 | 名称 | 耗时 | 结果说明 |
| --- | --- | --- | ---: | --- |
| 通过 | pref | 王二小 | 316ms | 97/97 site entries have name/key and api |
| 未通过 | pref | 菜妮丝 | 238ms | response is not valid JSON |
| 未通过 | pref | 饭太硬 | 5ms | UnicodeEncodeError: 'latin-1' codec can't encode characters in position 4-6: ordinal not i |
| 未通过 | pref | 肥猫 | 5ms | UnicodeEncodeError: 'latin-1' codec can't encode characters in position 0-1: ordinal not i |
| 未通过 | pref | 少儿频道 | 712ms | response is not valid JSON |
| 通过 | pref | 俊哥 | 1147ms | 24/24 site entries have name/key and api |
| 未通过 | pref | 小盒子 | 192ms | response is not valid JSON |
| 未通过 | pref | 4k云盘接口 | 304ms | URLError: <urlopen error [Errno -2] Name or service not known> |
| 未通过 | pref | 无意云 | 1167ms | URLError: <urlopen error [Errno -2] Name or service not known> |
| 未通过 | pref | 欧歌接口 | 3203ms | URLError: <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: Hostn |
| 未通过 | back | 小盒子4K | 91ms | response is not valid JSON |
| 通过 | back | 二月红接口 | 2657ms | 34/34 site entries have name/key and api |
| 未通过 | back | 欧歌免费 | 5ms | UnicodeEncodeError: 'ascii' codec can't encode characters in position 18-22: ordinal not i |
| 未通过 | back | 王二小接口 | 576ms | response is not valid JSON |
| 未通过 | back | 王二小放牛娃 | 346ms | response is not valid JSON |
| 通过 | back | 饭太硬 | 191ms | 50/50 site entries have name/key and api |
| 通过 | back | 潇洒 | 77ms | 111/111 site entries have name/key and api |
| 通过 | back | 牛二 | 566ms | 97/97 site entries have name/key and api |
| 未通过 | back | uuccc | 3447ms | response is not valid JSON |
| 未通过 | back | fmys | 1698ms | HTTPError: HTTP Error 404: Not Found |
| 未通过 | back | 饭太硬备用 | 433ms | response is not valid JSON |
| 未通过 | back | 新接口 | 2225ms | response is not valid JSON |
| 未通过 | back | ok线路1 | 412ms | response is not valid JSON |
| 通过 | back | 荐片 | 103ms | 36/36 site entries have name/key and api |
| 通过 | back | my interface | 428ms | 2/2 site entries have name/key and api |
| 通过 | back | 1号VIP源 | 2682ms | 36/36 site entries have name/key and api |
| 通过 | back | 软件内置源 | 641ms | 90/90 site entries have name/key and api |
| 通过 | back | ok线路2 | 323ms | 1/1 site entries have name/key and api |
| 未通过 | back | 11号托管源 | 58ms | response is not valid JSON |
| 未通过 | back | 摸鱼儿 | 309ms | HTTPError: HTTP Error 401:  |
| 未通过 | back | sss公用源 | 704ms | response is not valid JSON |
| 通过 | back | 牛儿 | 394ms | 97/97 site entries have name/key and api |
| 未通过 | back | 拾光 | 139ms | response is not valid JSON |
| 通过 | back | 神秘大佬 | 173ms | 152/152 site entries have name/key and api |
| 通过 | back | 潇洒Github备用 | 130ms | 111/111 site entries have name/key and api |
| 未通过 | back | 小苹果线路 | 196ms | HTTPError: HTTP Error 404: Not Found |
| 未通过 | back | 66号GitCode源 | 1161ms | HTTPError: HTTP Error 403: Forbidden |
| 未通过 | back | 金鹰 | 987ms | URLError: <urlopen error [Errno 111] Connection refused> |

> 通过仅表示探测时接口可访问且配置结构符合基本 TVBox sites 格式，不保证具体影片、解析线路或播放源可用。
