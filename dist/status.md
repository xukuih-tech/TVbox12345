# TVBox 接口探测状态

- 版本：**v2.5.0**
- 生成时间（UTC）：`2026-12-23T05:00:21Z`
- 严格通过：**16 / 38**
- 格式待确认：**0**

| 检测 | 分组 | 名称 | 耗时 | 结果说明 |
| --- | --- | --- | ---: | --- |
| 通过 | pref | 王二小 | 643ms | 98/98 site entries have name/key and api |
| 未通过 | pref | 菜妮丝 | 282ms | response is not valid JSON |
| 未通过 | pref | 饭太硬 | 4ms | UnicodeEncodeError: 'latin-1' codec can't encode characters in position 4-6: ordinal not i |
| 未通过 | pref | 肥猫 | 3ms | UnicodeEncodeError: 'latin-1' codec can't encode characters in position 0-1: ordinal not i |
| 未通过 | pref | 少儿频道 | 747ms | response is not valid JSON |
| 通过 | pref | 俊哥 | 1073ms | 24/24 site entries have name/key and api |
| 未通过 | pref | 小盒子 | 385ms | response is not valid JSON |
| 未通过 | pref | 4k云盘接口 | 134ms | URLError: <urlopen error [Errno -2] Name or service not known> |
| 未通过 | pref | 无意云 | 685ms | URLError: <urlopen error [Errno -2] Name or service not known> |
| 未通过 | pref | 欧歌接口 | 755ms | URLError: <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: Hostn |
| 未通过 | back | 小盒子4K | 228ms | response is not valid JSON |
| 通过 | back | 二月红接口 | 3053ms | 34/34 site entries have name/key and api |
| 未通过 | back | 欧歌免费 | 4ms | UnicodeEncodeError: 'ascii' codec can't encode characters in position 18-22: ordinal not i |
| 未通过 | back | 王二小接口 | 747ms | response is not valid JSON |
| 未通过 | back | 王二小放牛娃 | 548ms | response is not valid JSON |
| 通过 | back | 饭太硬 | 174ms | 49/49 site entries have name/key and api |
| 通过 | back | 潇洒 | 77ms | 110/110 site entries have name/key and api |
| 通过 | back | 牛二 | 639ms | 98/98 site entries have name/key and api |
| 未通过 | back | uuccc | 10987ms | response is not valid JSON |
| 未通过 | back | fmys | 2184ms | HTTPError: HTTP Error 404: Not Found |
| 未通过 | back | 饭太硬备用 | 381ms | response is not valid JSON |
| 未通过 | back | 新接口 | 3976ms | response is not valid JSON |
| 未通过 | back | ok线路1 | 172ms | response is not valid JSON |
| 通过 | back | 荐片 | 124ms | 36/36 site entries have name/key and api |
| 通过 | back | my interface | 474ms | 2/2 site entries have name/key and api |
| 通过 | back | 1号VIP源 | 1688ms | 37/37 site entries have name/key and api |
| 通过 | back | 软件内置源 | 956ms | 90/90 site entries have name/key and api |
| 通过 | back | ok线路2 | 52ms | 1/1 site entries have name/key and api |
| 未通过 | back | 11号托管源 | 55ms | response is not valid JSON |
| 通过 | back | 摸鱼儿 | 635ms | 101/101 site entries have name/key and api |
| 未通过 | back | sss公用源 | 747ms | response is not valid JSON |
| 通过 | back | 牛儿 | 501ms | 98/98 site entries have name/key and api |
| 未通过 | back | 拾光 | 101ms | response is not valid JSON |
| 通过 | back | 神秘大佬 | 126ms | 152/152 site entries have name/key and api |
| 通过 | back | 潇洒Github备用 | 86ms | 110/110 site entries have name/key and api |
| 未通过 | back | 小苹果线路 | 62ms | HTTPError: HTTP Error 404: Not Found |
| 未通过 | back | 66号GitCode源 | 1382ms | HTTPError: HTTP Error 403: Forbidden |
| 通过 | back | 金鹰 | 3558ms | 106/106 site entries have name/key and api |

> 通过仅表示探测时接口可访问且配置结构符合基本 TVBox sites 格式，不保证具体影片、解析线路或播放源可用。
