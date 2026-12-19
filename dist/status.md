# TVBox 接口探测状态

- 版本：**v2.5.0**
- 生成时间（UTC）：`2026-12-19T11:35:38Z`
- 严格通过：**16 / 38**
- 格式待确认：**0**

| 检测 | 分组 | 名称 | 耗时 | 结果说明 |
| --- | --- | --- | ---: | --- |
| 通过 | pref | 王二小 | 379ms | 97/97 site entries have name/key and api |
| 未通过 | pref | 菜妮丝 | 296ms | response is not valid JSON |
| 未通过 | pref | 饭太硬 | 5ms | UnicodeEncodeError: 'latin-1' codec can't encode characters in position 4-6: ordinal not i |
| 未通过 | pref | 肥猫 | 5ms | UnicodeEncodeError: 'latin-1' codec can't encode characters in position 0-1: ordinal not i |
| 未通过 | pref | 少儿频道 | 781ms | response is not valid JSON |
| 通过 | pref | 俊哥 | 967ms | 24/24 site entries have name/key and api |
| 未通过 | pref | 小盒子 | 410ms | response is not valid JSON |
| 未通过 | pref | 4k云盘接口 | 179ms | URLError: <urlopen error [Errno -2] Name or service not known> |
| 未通过 | pref | 无意云 | 444ms | URLError: <urlopen error [Errno -2] Name or service not known> |
| 未通过 | pref | 欧歌接口 | 628ms | URLError: <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: Hostn |
| 未通过 | back | 小盒子4K | 159ms | response is not valid JSON |
| 通过 | back | 二月红接口 | 3618ms | 34/34 site entries have name/key and api |
| 未通过 | back | 欧歌免费 | 5ms | UnicodeEncodeError: 'ascii' codec can't encode characters in position 18-22: ordinal not i |
| 未通过 | back | 王二小接口 | 848ms | response is not valid JSON |
| 未通过 | back | 王二小放牛娃 | 661ms | response is not valid JSON |
| 通过 | back | 饭太硬 | 184ms | 49/49 site entries have name/key and api |
| 通过 | back | 潇洒 | 66ms | 111/111 site entries have name/key and api |
| 通过 | back | 牛二 | 363ms | 97/97 site entries have name/key and api |
| 未通过 | back | uuccc | 154ms | ConnectionResetError: [Errno 104] Connection reset by peer |
| 未通过 | back | fmys | 1239ms | HTTPError: HTTP Error 404: Not Found |
| 未通过 | back | 饭太硬备用 | 374ms | response is not valid JSON |
| 未通过 | back | 新接口 | 6578ms | response is not valid JSON |
| 未通过 | back | ok线路1 | 328ms | response is not valid JSON |
| 通过 | back | 荐片 | 84ms | 36/36 site entries have name/key and api |
| 通过 | back | my interface | 397ms | 2/2 site entries have name/key and api |
| 通过 | back | 1号VIP源 | 1148ms | 37/37 site entries have name/key and api |
| 通过 | back | 软件内置源 | 568ms | 90/90 site entries have name/key and api |
| 通过 | back | ok线路2 | 149ms | 1/1 site entries have name/key and api |
| 未通过 | back | 11号托管源 | 37ms | response is not valid JSON |
| 通过 | back | 摸鱼儿 | 401ms | 101/101 site entries have name/key and api |
| 未通过 | back | sss公用源 | 675ms | response is not valid JSON |
| 通过 | back | 牛儿 | 352ms | 97/97 site entries have name/key and api |
| 未通过 | back | 拾光 | 182ms | response is not valid JSON |
| 通过 | back | 神秘大佬 | 86ms | 153/153 site entries have name/key and api |
| 通过 | back | 潇洒Github备用 | 50ms | 111/111 site entries have name/key and api |
| 未通过 | back | 小苹果线路 | 460ms | HTTPError: HTTP Error 404: Not Found |
| 未通过 | back | 66号GitCode源 | 759ms | HTTPError: HTTP Error 418:  |
| 通过 | back | 金鹰 | 4599ms | 106/106 site entries have name/key and api |

> 通过仅表示探测时接口可访问且配置结构符合基本 TVBox sites 格式，不保证具体影片、解析线路或播放源可用。
