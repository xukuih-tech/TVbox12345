# TVBox 接口探测状态

- 版本：**v2.5.0**
- 生成时间（UTC）：`2026-12-17T21:51:05Z`
- 严格通过：**16 / 38**
- 格式待确认：**0**

| 检测 | 分组 | 名称 | 耗时 | 结果说明 |
| --- | --- | --- | ---: | --- |
| 通过 | pref | 王二小 | 465ms | 97/97 site entries have name/key and api |
| 未通过 | pref | 菜妮丝 | 256ms | response is not valid JSON |
| 未通过 | pref | 饭太硬 | 31ms | UnicodeEncodeError: 'latin-1' codec can't encode characters in position 4-6: ordinal not i |
| 未通过 | pref | 肥猫 | 3ms | UnicodeEncodeError: 'latin-1' codec can't encode characters in position 0-1: ordinal not i |
| 未通过 | pref | 少儿频道 | 787ms | response is not valid JSON |
| 通过 | pref | 俊哥 | 1050ms | 24/24 site entries have name/key and api |
| 未通过 | pref | 小盒子 | 147ms | response is not valid JSON |
| 未通过 | pref | 4k云盘接口 | 191ms | URLError: <urlopen error [Errno -2] Name or service not known> |
| 未通过 | pref | 无意云 | 901ms | URLError: <urlopen error [Errno -2] Name or service not known> |
| 未通过 | pref | 欧歌接口 | 467ms | URLError: <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: Hostn |
| 未通过 | back | 小盒子4K | 78ms | response is not valid JSON |
| 通过 | back | 二月红接口 | 1663ms | 34/34 site entries have name/key and api |
| 未通过 | back | 欧歌免费 | 4ms | UnicodeEncodeError: 'ascii' codec can't encode characters in position 18-22: ordinal not i |
| 未通过 | back | 王二小接口 | 609ms | response is not valid JSON |
| 未通过 | back | 王二小放牛娃 | 374ms | response is not valid JSON |
| 通过 | back | 饭太硬 | 191ms | 50/50 site entries have name/key and api |
| 通过 | back | 潇洒 | 120ms | 111/111 site entries have name/key and api |
| 通过 | back | 牛二 | 304ms | 97/97 site entries have name/key and api |
| 未通过 | back | uuccc | 1775ms | response is not valid JSON |
| 未通过 | back | fmys | 1585ms | HTTPError: HTTP Error 404: Not Found |
| 未通过 | back | 饭太硬备用 | 838ms | response is not valid JSON |
| 未通过 | back | 新接口 | 1867ms | response is not valid JSON |
| 未通过 | back | ok线路1 | 536ms | response is not valid JSON |
| 通过 | back | 荐片 | 166ms | 36/36 site entries have name/key and api |
| 通过 | back | my interface | 417ms | 2/2 site entries have name/key and api |
| 通过 | back | 1号VIP源 | 1640ms | 36/36 site entries have name/key and api |
| 通过 | back | 软件内置源 | 597ms | 90/90 site entries have name/key and api |
| 通过 | back | ok线路2 | 313ms | 1/1 site entries have name/key and api |
| 未通过 | back | 11号托管源 | 60ms | response is not valid JSON |
| 通过 | back | 摸鱼儿 | 505ms | 101/101 site entries have name/key and api |
| 未通过 | back | sss公用源 | 700ms | response is not valid JSON |
| 通过 | back | 牛儿 | 503ms | 97/97 site entries have name/key and api |
| 未通过 | back | 拾光 | 162ms | response is not valid JSON |
| 通过 | back | 神秘大佬 | 214ms | 152/152 site entries have name/key and api |
| 通过 | back | 潇洒Github备用 | 176ms | 111/111 site entries have name/key and api |
| 未通过 | back | 小苹果线路 | 197ms | HTTPError: HTTP Error 404: Not Found |
| 未通过 | back | 66号GitCode源 | 1085ms | HTTPError: HTTP Error 418:  |
| 通过 | back | 金鹰 | 1062ms | 106/106 site entries have name/key and api |

> 通过仅表示探测时接口可访问且配置结构符合基本 TVBox sites 格式，不保证具体影片、解析线路或播放源可用。
