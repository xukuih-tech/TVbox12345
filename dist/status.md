# TVBox 接口探测状态

- 版本：**v2.5.0**
- 生成时间（UTC）：`2026-12-11T05:26:20Z`
- 严格通过：**15 / 38**
- 格式待确认：**0**

| 检测 | 分组 | 名称 | 耗时 | 结果说明 |
| --- | --- | --- | ---: | --- |
| 通过 | pref | 王二小 | 659ms | 97/97 site entries have name/key and api |
| 未通过 | pref | 菜妮丝 | 238ms | response is not valid JSON |
| 未通过 | pref | 饭太硬 | 4ms | UnicodeEncodeError: 'latin-1' codec can't encode characters in position 4-6: ordinal not i |
| 未通过 | pref | 肥猫 | 4ms | UnicodeEncodeError: 'latin-1' codec can't encode characters in position 0-1: ordinal not i |
| 未通过 | pref | 少儿频道 | 779ms | response is not valid JSON |
| 通过 | pref | 俊哥 | 1403ms | 24/24 site entries have name/key and api |
| 未通过 | pref | 小盒子 | 504ms | response is not valid JSON |
| 未通过 | pref | 4k云盘接口 | 151ms | URLError: <urlopen error [Errno -2] Name or service not known> |
| 未通过 | pref | 无意云 | 1102ms | URLError: <urlopen error [Errno -2] Name or service not known> |
| 未通过 | pref | 欧歌接口 | 828ms | URLError: <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: Hostn |
| 未通过 | back | 小盒子4K | 132ms | response is not valid JSON |
| 通过 | back | 二月红接口 | 2064ms | 34/34 site entries have name/key and api |
| 未通过 | back | 欧歌免费 | 4ms | UnicodeEncodeError: 'ascii' codec can't encode characters in position 18-22: ordinal not i |
| 未通过 | back | 王二小接口 | 12465ms | URLError: <urlopen error [Errno 101] Network is unreachable> |
| 未通过 | back | 王二小放牛娃 | 12307ms | URLError: <urlopen error [Errno 101] Network is unreachable> |
| 通过 | back | 饭太硬 | 181ms | 50/50 site entries have name/key and api |
| 通过 | back | 潇洒 | 99ms | 111/111 site entries have name/key and api |
| 通过 | back | 牛二 | 461ms | 97/97 site entries have name/key and api |
| 未通过 | back | uuccc | 1458ms | response is not valid JSON |
| 未通过 | back | fmys | 1791ms | HTTPError: HTTP Error 404: Not Found |
| 未通过 | back | 饭太硬备用 | 675ms | response is not valid JSON |
| 未通过 | back | 新接口 | 1893ms | response is not valid JSON |
| 未通过 | back | ok线路1 | 302ms | response is not valid JSON |
| 通过 | back | 荐片 | 210ms | 36/36 site entries have name/key and api |
| 通过 | back | my interface | 459ms | 2/2 site entries have name/key and api |
| 通过 | back | 1号VIP源 | 1503ms | 36/36 site entries have name/key and api |
| 通过 | back | 软件内置源 | 1771ms | 90/90 site entries have name/key and api |
| 通过 | back | ok线路2 | 303ms | 1/1 site entries have name/key and api |
| 未通过 | back | 11号托管源 | 70ms | response is not valid JSON |
| 未通过 | back | 摸鱼儿 | 413ms | HTTPError: HTTP Error 401:  |
| 未通过 | back | sss公用源 | 866ms | response is not valid JSON |
| 通过 | back | 牛儿 | 438ms | 97/97 site entries have name/key and api |
| 未通过 | back | 拾光 | 208ms | response is not valid JSON |
| 通过 | back | 神秘大佬 | 203ms | 151/151 site entries have name/key and api |
| 通过 | back | 潇洒Github备用 | 205ms | 111/111 site entries have name/key and api |
| 未通过 | back | 小苹果线路 | 156ms | HTTPError: HTTP Error 404: Not Found |
| 未通过 | back | 66号GitCode源 | 1414ms | HTTPError: HTTP Error 418:  |
| 通过 | back | 金鹰 | 1548ms | 106/106 site entries have name/key and api |

> 通过仅表示探测时接口可访问且配置结构符合基本 TVBox sites 格式，不保证具体影片、解析线路或播放源可用。
