# TVBox 接口探测状态

- 版本：**v2.5.0**
- 生成时间（UTC）：`2026-12-23T13:13:24Z`
- 严格通过：**16 / 38**
- 格式待确认：**0**

| 检测 | 分组 | 名称 | 耗时 | 结果说明 |
| --- | --- | --- | ---: | --- |
| 通过 | pref | 王二小 | 831ms | 98/98 site entries have name/key and api |
| 未通过 | pref | 菜妮丝 | 291ms | response is not valid JSON |
| 未通过 | pref | 饭太硬 | 5ms | UnicodeEncodeError: 'latin-1' codec can't encode characters in position 4-6: ordinal not i |
| 未通过 | pref | 肥猫 | 5ms | UnicodeEncodeError: 'latin-1' codec can't encode characters in position 0-1: ordinal not i |
| 未通过 | pref | 少儿频道 | 455ms | response is not valid JSON |
| 通过 | pref | 俊哥 | 1013ms | 24/24 site entries have name/key and api |
| 未通过 | pref | 小盒子 | 357ms | response is not valid JSON |
| 未通过 | pref | 4k云盘接口 | 121ms | URLError: <urlopen error [Errno -2] Name or service not known> |
| 未通过 | pref | 无意云 | 473ms | URLError: <urlopen error [Errno -2] Name or service not known> |
| 未通过 | pref | 欧歌接口 | 510ms | URLError: <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: Hostn |
| 未通过 | back | 小盒子4K | 211ms | response is not valid JSON |
| 通过 | back | 二月红接口 | 2210ms | 34/34 site entries have name/key and api |
| 未通过 | back | 欧歌免费 | 9ms | UnicodeEncodeError: 'ascii' codec can't encode characters in position 18-22: ordinal not i |
| 未通过 | back | 王二小接口 | 674ms | response is not valid JSON |
| 未通过 | back | 王二小放牛娃 | 537ms | response is not valid JSON |
| 通过 | back | 饭太硬 | 168ms | 49/49 site entries have name/key and api |
| 通过 | back | 潇洒 | 106ms | 110/110 site entries have name/key and api |
| 通过 | back | 牛二 | 783ms | 98/98 site entries have name/key and api |
| 未通过 | back | uuccc | 1280ms | response is not valid JSON |
| 未通过 | back | fmys | 1627ms | HTTPError: HTTP Error 404: Not Found |
| 未通过 | back | 饭太硬备用 | 390ms | response is not valid JSON |
| 未通过 | back | 新接口 | 1676ms | response is not valid JSON |
| 未通过 | back | ok线路1 | 57ms | response is not valid JSON |
| 通过 | back | 荐片 | 76ms | 36/36 site entries have name/key and api |
| 通过 | back | my interface | 514ms | 2/2 site entries have name/key and api |
| 通过 | back | 1号VIP源 | 1840ms | 37/37 site entries have name/key and api |
| 通过 | back | 软件内置源 | 763ms | 90/90 site entries have name/key and api |
| 通过 | back | ok线路2 | 107ms | 1/1 site entries have name/key and api |
| 未通过 | back | 11号托管源 | 33ms | response is not valid JSON |
| 通过 | back | 摸鱼儿 | 862ms | 101/101 site entries have name/key and api |
| 未通过 | back | sss公用源 | 623ms | response is not valid JSON |
| 通过 | back | 牛儿 | 566ms | 98/98 site entries have name/key and api |
| 未通过 | back | 拾光 | 202ms | response is not valid JSON |
| 通过 | back | 神秘大佬 | 160ms | 152/152 site entries have name/key and api |
| 通过 | back | 潇洒Github备用 | 128ms | 110/110 site entries have name/key and api |
| 未通过 | back | 小苹果线路 | 30ms | HTTPError: HTTP Error 404: Not Found |
| 未通过 | back | 66号GitCode源 | 1342ms | HTTPError: HTTP Error 403: Forbidden |
| 通过 | back | 金鹰 | 3075ms | 106/106 site entries have name/key and api |

> 通过仅表示探测时接口可访问且配置结构符合基本 TVBox sites 格式，不保证具体影片、解析线路或播放源可用。
