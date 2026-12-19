# TVBox 接口探测状态

- 版本：**v2.5.0**
- 生成时间（UTC）：`2026-12-19T20:56:27Z`
- 严格通过：**16 / 38**
- 格式待确认：**0**

| 检测 | 分组 | 名称 | 耗时 | 结果说明 |
| --- | --- | --- | ---: | --- |
| 通过 | pref | 王二小 | 874ms | 97/97 site entries have name/key and api |
| 未通过 | pref | 菜妮丝 | 511ms | response is not valid JSON |
| 未通过 | pref | 饭太硬 | 4ms | UnicodeEncodeError: 'latin-1' codec can't encode characters in position 4-6: ordinal not i |
| 未通过 | pref | 肥猫 | 4ms | UnicodeEncodeError: 'latin-1' codec can't encode characters in position 0-1: ordinal not i |
| 未通过 | pref | 少儿频道 | 736ms | response is not valid JSON |
| 通过 | pref | 俊哥 | 1036ms | 24/24 site entries have name/key and api |
| 未通过 | pref | 小盒子 | 367ms | response is not valid JSON |
| 未通过 | pref | 4k云盘接口 | 243ms | URLError: <urlopen error [Errno -2] Name or service not known> |
| 未通过 | pref | 无意云 | 1116ms | URLError: <urlopen error [Errno -2] Name or service not known> |
| 未通过 | pref | 欧歌接口 | 765ms | URLError: <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: Hostn |
| 未通过 | back | 小盒子4K | 210ms | response is not valid JSON |
| 通过 | back | 二月红接口 | 1918ms | 34/34 site entries have name/key and api |
| 未通过 | back | 欧歌免费 | 4ms | UnicodeEncodeError: 'ascii' codec can't encode characters in position 18-22: ordinal not i |
| 未通过 | back | 王二小接口 | 1351ms | response is not valid JSON |
| 未通过 | back | 王二小放牛娃 | 800ms | response is not valid JSON |
| 通过 | back | 饭太硬 | 237ms | 49/49 site entries have name/key and api |
| 通过 | back | 潇洒 | 100ms | 111/111 site entries have name/key and api |
| 通过 | back | 牛二 | 800ms | 97/97 site entries have name/key and api |
| 未通过 | back | uuccc | 590ms | ConnectionResetError: [Errno 104] Connection reset by peer |
| 未通过 | back | fmys | 1812ms | HTTPError: HTTP Error 404: Not Found |
| 未通过 | back | 饭太硬备用 | 490ms | response is not valid JSON |
| 未通过 | back | 新接口 | 1768ms | response is not valid JSON |
| 未通过 | back | ok线路1 | 74ms | response is not valid JSON |
| 通过 | back | 荐片 | 111ms | 36/36 site entries have name/key and api |
| 通过 | back | my interface | 471ms | 2/2 site entries have name/key and api |
| 通过 | back | 1号VIP源 | 1758ms | 37/37 site entries have name/key and api |
| 通过 | back | 软件内置源 | 740ms | 90/90 site entries have name/key and api |
| 通过 | back | ok线路2 | 77ms | 1/1 site entries have name/key and api |
| 未通过 | back | 11号托管源 | 230ms | response is not valid JSON |
| 通过 | back | 摸鱼儿 | 603ms | 101/101 site entries have name/key and api |
| 未通过 | back | sss公用源 | 936ms | response is not valid JSON |
| 通过 | back | 牛儿 | 408ms | 97/97 site entries have name/key and api |
| 未通过 | back | 拾光 | 169ms | response is not valid JSON |
| 通过 | back | 神秘大佬 | 151ms | 153/153 site entries have name/key and api |
| 通过 | back | 潇洒Github备用 | 112ms | 111/111 site entries have name/key and api |
| 未通过 | back | 小苹果线路 | 265ms | HTTPError: HTTP Error 404: Not Found |
| 未通过 | back | 66号GitCode源 | 1452ms | HTTPError: HTTP Error 403: Forbidden |
| 通过 | back | 金鹰 | 1662ms | 106/106 site entries have name/key and api |

> 通过仅表示探测时接口可访问且配置结构符合基本 TVBox sites 格式，不保证具体影片、解析线路或播放源可用。
