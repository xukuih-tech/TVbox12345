# TVBox 接口探测状态

- 版本：**v2.5.0**
- 生成时间（UTC）：`2026-12-31T13:58:59Z`
- 严格通过：**16 / 38**
- 格式待确认：**0**

| 检测 | 分组 | 名称 | 耗时 | 结果说明 |
| --- | --- | --- | ---: | --- |
| 通过 | pref | 王二小 | 697ms | 99/99 site entries have name/key and api |
| 未通过 | pref | 菜妮丝 | 278ms | response is not valid JSON |
| 未通过 | pref | 饭太硬 | 5ms | UnicodeEncodeError: 'latin-1' codec can't encode characters in position 4-6: ordinal not i |
| 未通过 | pref | 肥猫 | 5ms | UnicodeEncodeError: 'latin-1' codec can't encode characters in position 0-1: ordinal not i |
| 未通过 | pref | 少儿频道 | 765ms | response is not valid JSON |
| 通过 | pref | 俊哥 | 1069ms | 24/24 site entries have name/key and api |
| 通过 | pref | 小盒子 | 434ms | 123/123 site entries have name/key and api |
| 未通过 | pref | 4k云盘接口 | 121ms | URLError: <urlopen error [Errno -2] Name or service not known> |
| 未通过 | pref | 无意云 | 502ms | URLError: <urlopen error [Errno -2] Name or service not known> |
| 未通过 | pref | 欧歌接口 | 591ms | URLError: <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: Hostn |
| 未通过 | back | 小盒子4K | 212ms | response is not valid JSON |
| 通过 | back | 二月红接口 | 1984ms | 34/34 site entries have name/key and api |
| 未通过 | back | 欧歌免费 | 5ms | UnicodeEncodeError: 'ascii' codec can't encode characters in position 18-22: ordinal not i |
| 未通过 | back | 王二小接口 | 567ms | response is not valid JSON |
| 未通过 | back | 王二小放牛娃 | 752ms | response is not valid JSON |
| 通过 | back | 饭太硬 | 162ms | 49/49 site entries have name/key and api |
| 通过 | back | 潇洒 | 76ms | 111/111 site entries have name/key and api |
| 通过 | back | 牛二 | 1168ms | 99/99 site entries have name/key and api |
| 未通过 | back | uuccc | 1265ms | response is not valid JSON |
| 未通过 | back | fmys | 1927ms | HTTPError: HTTP Error 404: Not Found |
| 未通过 | back | 饭太硬备用 | 604ms | response is not valid JSON |
| 未通过 | back | 新接口 | 12654ms | TimeoutError: The read operation timed out |
| 未通过 | back | ok线路1 | 91ms | response is not valid JSON |
| 通过 | back | 荐片 | 92ms | 36/36 site entries have name/key and api |
| 通过 | back | my interface | 758ms | 65/65 site entries have name/key and api |
| 通过 | back | 1号VIP源 | 5564ms | 37/37 site entries have name/key and api |
| 通过 | back | 软件内置源 | 717ms | 65/65 site entries have name/key and api |
| 通过 | back | ok线路2 | 153ms | 1/1 site entries have name/key and api |
| 未通过 | back | 11号托管源 | 52ms | response is not valid JSON |
| 通过 | back | 摸鱼儿 | 776ms | 100/100 site entries have name/key and api |
| 未通过 | back | sss公用源 | 775ms | response is not valid JSON |
| 通过 | back | 牛儿 | 521ms | 99/99 site entries have name/key and api |
| 未通过 | back | 拾光 | 176ms | response is not valid JSON |
| 通过 | back | 神秘大佬 | 141ms | 158/158 site entries have name/key and api |
| 通过 | back | 潇洒Github备用 | 125ms | 111/111 site entries have name/key and api |
| 未通过 | back | 小苹果线路 | 104ms | HTTPError: HTTP Error 404: Not Found |
| 未通过 | back | 66号GitCode源 | 1535ms | HTTPError: HTTP Error 418:  |
| 未通过 | back | 金鹰 | 10873ms | ConnectionResetError: [Errno 104] Connection reset by peer |

> 通过仅表示探测时接口可访问且配置结构符合基本 TVBox sites 格式，不保证具体影片、解析线路或播放源可用。
