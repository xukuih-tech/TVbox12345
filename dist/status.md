# TVBox 接口探测状态

- 版本：**v2.5.0**
- 生成时间（UTC）：`2026-12-22T13:36:55Z`
- 严格通过：**15 / 38**
- 格式待确认：**0**

| 检测 | 分组 | 名称 | 耗时 | 结果说明 |
| --- | --- | --- | ---: | --- |
| 通过 | pref | 王二小 | 305ms | 98/98 site entries have name/key and api |
| 未通过 | pref | 菜妮丝 | 154ms | response is not valid JSON |
| 未通过 | pref | 饭太硬 | 33ms | UnicodeEncodeError: 'latin-1' codec can't encode characters in position 4-6: ordinal not i |
| 未通过 | pref | 肥猫 | 5ms | UnicodeEncodeError: 'latin-1' codec can't encode characters in position 0-1: ordinal not i |
| 未通过 | pref | 少儿频道 | 746ms | response is not valid JSON |
| 通过 | pref | 俊哥 | 893ms | 24/24 site entries have name/key and api |
| 未通过 | pref | 小盒子 | 291ms | response is not valid JSON |
| 未通过 | pref | 4k云盘接口 | 352ms | URLError: <urlopen error [Errno -2] Name or service not known> |
| 未通过 | pref | 无意云 | 1069ms | URLError: <urlopen error [Errno -2] Name or service not known> |
| 未通过 | pref | 欧歌接口 | 739ms | URLError: <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: Hostn |
| 未通过 | back | 小盒子4K | 32ms | response is not valid JSON |
| 通过 | back | 二月红接口 | 2725ms | 34/34 site entries have name/key and api |
| 未通过 | back | 欧歌免费 | 10ms | UnicodeEncodeError: 'ascii' codec can't encode characters in position 18-22: ordinal not i |
| 未通过 | back | 王二小接口 | 880ms | response is not valid JSON |
| 未通过 | back | 王二小放牛娃 | 868ms | response is not valid JSON |
| 通过 | back | 饭太硬 | 106ms | 49/49 site entries have name/key and api |
| 通过 | back | 潇洒 | 64ms | 110/110 site entries have name/key and api |
| 通过 | back | 牛二 | 301ms | 98/98 site entries have name/key and api |
| 未通过 | back | uuccc | 1383ms | response is not valid JSON |
| 未通过 | back | fmys | 1519ms | HTTPError: HTTP Error 404: Not Found |
| 未通过 | back | 饭太硬备用 | 397ms | response is not valid JSON |
| 未通过 | back | 新接口 | 3256ms | response is not valid JSON |
| 未通过 | back | ok线路1 | 271ms | response is not valid JSON |
| 通过 | back | 荐片 | 60ms | 36/36 site entries have name/key and api |
| 通过 | back | my interface | 415ms | 2/2 site entries have name/key and api |
| 通过 | back | 1号VIP源 | 1477ms | 37/37 site entries have name/key and api |
| 通过 | back | 软件内置源 | 588ms | 90/90 site entries have name/key and api |
| 通过 | back | ok线路2 | 123ms | 1/1 site entries have name/key and api |
| 未通过 | back | 11号托管源 | 28ms | response is not valid JSON |
| 通过 | back | 摸鱼儿 | 298ms | 101/101 site entries have name/key and api |
| 未通过 | back | sss公用源 | 612ms | response is not valid JSON |
| 通过 | back | 牛儿 | 252ms | 98/98 site entries have name/key and api |
| 未通过 | back | 拾光 | 129ms | response is not valid JSON |
| 通过 | back | 神秘大佬 | 174ms | 152/152 site entries have name/key and api |
| 通过 | back | 潇洒Github备用 | 200ms | 110/110 site entries have name/key and api |
| 未通过 | back | 小苹果线路 | 237ms | HTTPError: HTTP Error 404: Not Found |
| 未通过 | back | 66号GitCode源 | 1127ms | HTTPError: HTTP Error 418:  |
| 未通过 | back | 金鹰 | 11022ms | ConnectionResetError: [Errno 104] Connection reset by peer |

> 通过仅表示探测时接口可访问且配置结构符合基本 TVBox sites 格式，不保证具体影片、解析线路或播放源可用。
