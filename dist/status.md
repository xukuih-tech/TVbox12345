# TVBox 接口探测状态

- 版本：**v2.3.0**
- 生成时间（UTC）：`2026-12-09T15:37:57Z`
- 严格通过：**15 / 38**
- 格式待确认：**0**

| 检测 | 分组 | 名称 | 耗时 | 结果说明 |
| --- | --- | --- | ---: | --- |
| 通过 | pref | 王二小 | 829ms | 97/97 site entries have name/key and api |
| 未通过 | pref | 菜妮丝 | 299ms | response is not valid JSON |
| 未通过 | pref | 饭太硬 | 4ms | UnicodeEncodeError: 'latin-1' codec can't encode characters in position 4-6: ordinal not i |
| 未通过 | pref | 肥猫 | 3ms | UnicodeEncodeError: 'latin-1' codec can't encode characters in position 0-1: ordinal not i |
| 未通过 | pref | 少儿频道 | 245ms | response is not valid JSON |
| 通过 | pref | 俊哥 | 1018ms | 24/24 site entries have name/key and api |
| 未通过 | pref | 小盒子 | 367ms | response is not valid JSON |
| 未通过 | pref | 4k云盘接口 | 21ms | URLError: <urlopen error [Errno -2] Name or service not known> |
| 未通过 | pref | 无意云 | 481ms | URLError: <urlopen error [Errno -2] Name or service not known> |
| 未通过 | pref | 欧歌接口 | 676ms | URLError: <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: Hostn |
| 未通过 | back | 小盒子4K | 220ms | response is not valid JSON |
| 通过 | back | 二月红接口 | 2107ms | 34/34 site entries have name/key and api |
| 未通过 | back | 欧歌免费 | 3ms | UnicodeEncodeError: 'ascii' codec can't encode characters in position 18-22: ordinal not i |
| 未通过 | back | 王二小接口 | 690ms | response is not valid JSON |
| 未通过 | back | 王二小放牛娃 | 596ms | response is not valid JSON |
| 通过 | back | 饭太硬 | 210ms | 50/50 site entries have name/key and api |
| 通过 | back | 潇洒 | 206ms | 112/112 site entries have name/key and api |
| 通过 | back | 牛二 | 714ms | 97/97 site entries have name/key and api |
| 未通过 | back | uuccc | 562ms | ConnectionResetError: [Errno 104] Connection reset by peer |
| 未通过 | back | fmys | 1438ms | HTTPError: HTTP Error 404: Not Found |
| 未通过 | back | 饭太硬备用 | 477ms | response is not valid JSON |
| 未通过 | back | 新接口 | 2423ms | response is not valid JSON |
| 未通过 | back | ok线路1 | 373ms | response is not valid JSON |
| 通过 | back | 荐片 | 159ms | 36/36 site entries have name/key and api |
| 通过 | back | my interface | 1888ms | 2/2 site entries have name/key and api |
| 通过 | back | 1号VIP源 | 2414ms | 36/36 site entries have name/key and api |
| 通过 | back | 软件内置源 | 711ms | 90/90 site entries have name/key and api |
| 通过 | back | ok线路2 | 18ms | 1/1 site entries have name/key and api |
| 未通过 | back | 11号托管源 | 27ms | response is not valid JSON |
| 未通过 | back | 摸鱼儿 | 1086ms | HTTPError: HTTP Error 401:  |
| 未通过 | back | sss公用源 | 441ms | response is not valid JSON |
| 通过 | back | 牛儿 | 288ms | 97/97 site entries have name/key and api |
| 未通过 | back | 拾光 | 64ms | response is not valid JSON |
| 通过 | back | 神秘大佬 | 237ms | 161/161 site entries have name/key and api |
| 通过 | back | 潇洒Github备用 | 217ms | 112/112 site entries have name/key and api |
| 未通过 | back | 小苹果线路 | 18ms | HTTPError: HTTP Error 404: Not Found |
| 未通过 | back | 66号GitCode源 | 1329ms | HTTPError: HTTP Error 418:  |
| 通过 | back | 金鹰 | 1840ms | 106/106 site entries have name/key and api |

> 通过仅表示探测时接口可访问且配置结构符合基本 TVBox sites 格式，不保证具体影片、解析线路或播放源可用。
