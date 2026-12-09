# TVBox 接口探测状态

- 版本：**v2.1.0**
- 生成时间（UTC）：`2026-12-09T14:56:09Z`
- 严格通过：**15 / 38**
- 格式待确认：**0**

| 检测 | 分组 | 名称 | 耗时 | 结果说明 |
| --- | --- | --- | ---: | --- |
| 通过 | pref | 王二小 | 420ms | 97/97 site entries have name/key and api |
| 未通过 | pref | 菜妮丝 | 171ms | response is not valid JSON |
| 未通过 | pref | 饭太硬 | 8ms | UnicodeEncodeError: 'latin-1' codec can't encode characters in position 4-6: ordinal not i |
| 未通过 | pref | 肥猫 | 8ms | UnicodeEncodeError: 'latin-1' codec can't encode characters in position 0-1: ordinal not i |
| 未通过 | pref | 少儿频道 | 903ms | response is not valid JSON |
| 通过 | pref | 俊哥 | 797ms | 24/24 site entries have name/key and api |
| 未通过 | pref | 小盒子 | 227ms | response is not valid JSON |
| 未通过 | pref | 4k云盘接口 | 178ms | URLError: <urlopen error [Errno -2] Name or service not known> |
| 未通过 | pref | 无意云 | 757ms | URLError: <urlopen error [Errno -2] Name or service not known> |
| 未通过 | pref | 欧歌接口 | 554ms | URLError: <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: Hostn |
| 未通过 | back | 小盒子4K | 33ms | response is not valid JSON |
| 通过 | back | 二月红接口 | 1643ms | 34/34 site entries have name/key and api |
| 未通过 | back | 欧歌免费 | 5ms | UnicodeEncodeError: 'ascii' codec can't encode characters in position 18-22: ordinal not i |
| 未通过 | back | 王二小接口 | 861ms | response is not valid JSON |
| 未通过 | back | 王二小放牛娃 | 501ms | response is not valid JSON |
| 通过 | back | 饭太硬 | 104ms | 50/50 site entries have name/key and api |
| 通过 | back | 潇洒 | 86ms | 112/112 site entries have name/key and api |
| 通过 | back | 牛二 | 312ms | 97/97 site entries have name/key and api |
| 未通过 | back | uuccc | 238ms | ConnectionResetError: [Errno 104] Connection reset by peer |
| 未通过 | back | fmys | 1451ms | HTTPError: HTTP Error 404: Not Found |
| 未通过 | back | 饭太硬备用 | 349ms | response is not valid JSON |
| 未通过 | back | 新接口 | 1934ms | response is not valid JSON |
| 未通过 | back | ok线路1 | 283ms | response is not valid JSON |
| 通过 | back | 荐片 | 99ms | 36/36 site entries have name/key and api |
| 通过 | back | my interface | 371ms | 2/2 site entries have name/key and api |
| 通过 | back | 1号VIP源 | 2337ms | 36/36 site entries have name/key and api |
| 通过 | back | 软件内置源 | 548ms | 90/90 site entries have name/key and api |
| 通过 | back | ok线路2 | 130ms | 1/1 site entries have name/key and api |
| 未通过 | back | 11号托管源 | 76ms | response is not valid JSON |
| 未通过 | back | 摸鱼儿 | 259ms | HTTPError: HTTP Error 401:  |
| 未通过 | back | sss公用源 | 976ms | response is not valid JSON |
| 通过 | back | 牛儿 | 311ms | 97/97 site entries have name/key and api |
| 未通过 | back | 拾光 | 102ms | response is not valid JSON |
| 通过 | back | 神秘大佬 | 221ms | 161/161 site entries have name/key and api |
| 通过 | back | 潇洒Github备用 | 207ms | 112/112 site entries have name/key and api |
| 未通过 | back | 小苹果线路 | 235ms | HTTPError: HTTP Error 404: Not Found |
| 未通过 | back | 66号GitCode源 | 1078ms | HTTPError: HTTP Error 418:  |
| 通过 | back | 金鹰 | 2889ms | 106/106 site entries have name/key and api |

> 通过仅表示探测时接口可访问且配置结构符合基本 TVBox sites 格式，不保证具体影片、解析线路或播放源可用。
