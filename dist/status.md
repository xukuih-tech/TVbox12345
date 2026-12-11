# TVBox 接口探测状态

- 版本：**v2.5.0**
- 生成时间（UTC）：`2026-12-11T22:58:48Z`
- 严格通过：**15 / 38**
- 格式待确认：**0**

| 检测 | 分组 | 名称 | 耗时 | 结果说明 |
| --- | --- | --- | ---: | --- |
| 通过 | pref | 王二小 | 621ms | 97/97 site entries have name/key and api |
| 未通过 | pref | 菜妮丝 | 222ms | response is not valid JSON |
| 未通过 | pref | 饭太硬 | 4ms | UnicodeEncodeError: 'latin-1' codec can't encode characters in position 4-6: ordinal not i |
| 未通过 | pref | 肥猫 | 3ms | UnicodeEncodeError: 'latin-1' codec can't encode characters in position 0-1: ordinal not i |
| 未通过 | pref | 少儿频道 | 864ms | response is not valid JSON |
| 通过 | pref | 俊哥 | 876ms | 24/24 site entries have name/key and api |
| 未通过 | pref | 小盒子 | 232ms | response is not valid JSON |
| 未通过 | pref | 4k云盘接口 | 68ms | URLError: <urlopen error [Errno -2] Name or service not known> |
| 未通过 | pref | 无意云 | 549ms | URLError: <urlopen error [Errno -2] Name or service not known> |
| 未通过 | pref | 欧歌接口 | 571ms | URLError: <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: Hostn |
| 未通过 | back | 小盒子4K | 72ms | response is not valid JSON |
| 通过 | back | 二月红接口 | 1252ms | 34/34 site entries have name/key and api |
| 未通过 | back | 欧歌免费 | 3ms | UnicodeEncodeError: 'ascii' codec can't encode characters in position 18-22: ordinal not i |
| 未通过 | back | 王二小接口 | 1047ms | response is not valid JSON |
| 未通过 | back | 王二小放牛娃 | 1101ms | response is not valid JSON |
| 通过 | back | 饭太硬 | 140ms | 50/50 site entries have name/key and api |
| 通过 | back | 潇洒 | 76ms | 111/111 site entries have name/key and api |
| 通过 | back | 牛二 | 598ms | 97/97 site entries have name/key and api |
| 未通过 | back | uuccc | 1052ms | response is not valid JSON |
| 未通过 | back | fmys | 1251ms | HTTPError: HTTP Error 404: Not Found |
| 未通过 | back | 饭太硬备用 | 484ms | response is not valid JSON |
| 未通过 | back | 新接口 | 1251ms | response is not valid JSON |
| 未通过 | back | ok线路1 | 215ms | response is not valid JSON |
| 通过 | back | 荐片 | 199ms | 36/36 site entries have name/key and api |
| 通过 | back | my interface | 379ms | 2/2 site entries have name/key and api |
| 通过 | back | 1号VIP源 | 1032ms | 36/36 site entries have name/key and api |
| 通过 | back | 软件内置源 | 646ms | 90/90 site entries have name/key and api |
| 通过 | back | ok线路2 | 101ms | 1/1 site entries have name/key and api |
| 未通过 | back | 11号托管源 | 30ms | response is not valid JSON |
| 未通过 | back | 摸鱼儿 | 474ms | HTTPError: HTTP Error 401:  |
| 未通过 | back | sss公用源 | 393ms | response is not valid JSON |
| 通过 | back | 牛儿 | 173ms | 97/97 site entries have name/key and api |
| 未通过 | back | 拾光 | 90ms | response is not valid JSON |
| 通过 | back | 神秘大佬 | 234ms | 152/152 site entries have name/key and api |
| 通过 | back | 潇洒Github备用 | 179ms | 111/111 site entries have name/key and api |
| 未通过 | back | 小苹果线路 | 221ms | HTTPError: HTTP Error 404: Not Found |
| 未通过 | back | 66号GitCode源 | 1043ms | HTTPError: HTTP Error 418:  |
| 通过 | back | 金鹰 | 1358ms | 106/106 site entries have name/key and api |

> 通过仅表示探测时接口可访问且配置结构符合基本 TVBox sites 格式，不保证具体影片、解析线路或播放源可用。
