# TVBox 接口探测状态

- 版本：**v2.5.0**
- 生成时间（UTC）：`2026-12-18T21:40:02Z`
- 严格通过：**16 / 38**
- 格式待确认：**0**

| 检测 | 分组 | 名称 | 耗时 | 结果说明 |
| --- | --- | --- | ---: | --- |
| 通过 | pref | 王二小 | 755ms | 97/97 site entries have name/key and api |
| 未通过 | pref | 菜妮丝 | 321ms | response is not valid JSON |
| 未通过 | pref | 饭太硬 | 5ms | UnicodeEncodeError: 'latin-1' codec can't encode characters in position 4-6: ordinal not i |
| 未通过 | pref | 肥猫 | 4ms | UnicodeEncodeError: 'latin-1' codec can't encode characters in position 0-1: ordinal not i |
| 未通过 | pref | 少儿频道 | 1091ms | response is not valid JSON |
| 通过 | pref | 俊哥 | 941ms | 24/24 site entries have name/key and api |
| 未通过 | pref | 小盒子 | 431ms | response is not valid JSON |
| 未通过 | pref | 4k云盘接口 | 221ms | URLError: <urlopen error [Errno -2] Name or service not known> |
| 未通过 | pref | 无意云 | 967ms | URLError: <urlopen error [Errno -2] Name or service not known> |
| 未通过 | pref | 欧歌接口 | 525ms | URLError: <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: Hostn |
| 未通过 | back | 小盒子4K | 240ms | response is not valid JSON |
| 通过 | back | 二月红接口 | 1660ms | 34/34 site entries have name/key and api |
| 未通过 | back | 欧歌免费 | 4ms | UnicodeEncodeError: 'ascii' codec can't encode characters in position 18-22: ordinal not i |
| 未通过 | back | 王二小接口 | 923ms | response is not valid JSON |
| 未通过 | back | 王二小放牛娃 | 739ms | response is not valid JSON |
| 通过 | back | 饭太硬 | 167ms | 49/49 site entries have name/key and api |
| 通过 | back | 潇洒 | 126ms | 111/111 site entries have name/key and api |
| 通过 | back | 牛二 | 618ms | 97/97 site entries have name/key and api |
| 未通过 | back | uuccc | 1048ms | ConnectionResetError: [Errno 104] Connection reset by peer |
| 未通过 | back | fmys | 1588ms | HTTPError: HTTP Error 404: Not Found |
| 未通过 | back | 饭太硬备用 | 667ms | response is not valid JSON |
| 未通过 | back | 新接口 | 1710ms | response is not valid JSON |
| 未通过 | back | ok线路1 | 312ms | response is not valid JSON |
| 通过 | back | 荐片 | 195ms | 36/36 site entries have name/key and api |
| 通过 | back | my interface | 344ms | 2/2 site entries have name/key and api |
| 通过 | back | 1号VIP源 | 1312ms | 37/37 site entries have name/key and api |
| 通过 | back | 软件内置源 | 550ms | 90/90 site entries have name/key and api |
| 通过 | back | ok线路2 | 187ms | 1/1 site entries have name/key and api |
| 未通过 | back | 11号托管源 | 79ms | response is not valid JSON |
| 通过 | back | 摸鱼儿 | 772ms | 101/101 site entries have name/key and api |
| 未通过 | back | sss公用源 | 713ms | response is not valid JSON |
| 通过 | back | 牛儿 | 606ms | 97/97 site entries have name/key and api |
| 未通过 | back | 拾光 | 210ms | response is not valid JSON |
| 通过 | back | 神秘大佬 | 219ms | 153/153 site entries have name/key and api |
| 通过 | back | 潇洒Github备用 | 175ms | 111/111 site entries have name/key and api |
| 未通过 | back | 小苹果线路 | 423ms | HTTPError: HTTP Error 404: Not Found |
| 未通过 | back | 66号GitCode源 | 1169ms | HTTPError: HTTP Error 418:  |
| 通过 | back | 金鹰 | 3116ms | 106/106 site entries have name/key and api |

> 通过仅表示探测时接口可访问且配置结构符合基本 TVBox sites 格式，不保证具体影片、解析线路或播放源可用。
