# TVBox 接口探测状态

- 版本：**v2.5.0**
- 生成时间（UTC）：`2026-12-14T03:24:27Z`
- 严格通过：**16 / 38**
- 格式待确认：**0**

| 检测 | 分组 | 名称 | 耗时 | 结果说明 |
| --- | --- | --- | ---: | --- |
| 通过 | pref | 王二小 | 425ms | 97/97 site entries have name/key and api |
| 未通过 | pref | 菜妮丝 | 301ms | response is not valid JSON |
| 未通过 | pref | 饭太硬 | 4ms | UnicodeEncodeError: 'latin-1' codec can't encode characters in position 4-6: ordinal not i |
| 未通过 | pref | 肥猫 | 3ms | UnicodeEncodeError: 'latin-1' codec can't encode characters in position 0-1: ordinal not i |
| 未通过 | pref | 少儿频道 | 690ms | response is not valid JSON |
| 通过 | pref | 俊哥 | 1194ms | 24/24 site entries have name/key and api |
| 未通过 | pref | 小盒子 | 410ms | response is not valid JSON |
| 未通过 | pref | 4k云盘接口 | 2412ms | URLError: <urlopen error [Errno -2] Name or service not known> |
| 未通过 | pref | 无意云 | 964ms | URLError: <urlopen error [Errno -2] Name or service not known> |
| 未通过 | pref | 欧歌接口 | 731ms | URLError: <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: Hostn |
| 未通过 | back | 小盒子4K | 233ms | response is not valid JSON |
| 通过 | back | 二月红接口 | 2486ms | 34/34 site entries have name/key and api |
| 未通过 | back | 欧歌免费 | 3ms | UnicodeEncodeError: 'ascii' codec can't encode characters in position 18-22: ordinal not i |
| 未通过 | back | 王二小接口 | 863ms | response is not valid JSON |
| 未通过 | back | 王二小放牛娃 | 542ms | response is not valid JSON |
| 通过 | back | 饭太硬 | 214ms | 50/50 site entries have name/key and api |
| 通过 | back | 潇洒 | 104ms | 111/111 site entries have name/key and api |
| 通过 | back | 牛二 | 413ms | 97/97 site entries have name/key and api |
| 未通过 | back | uuccc | 1227ms | response is not valid JSON |
| 未通过 | back | fmys | 2216ms | HTTPError: HTTP Error 404: Not Found |
| 未通过 | back | 饭太硬备用 | 392ms | response is not valid JSON |
| 未通过 | back | 新接口 | 3163ms | response is not valid JSON |
| 未通过 | back | ok线路1 | 382ms | response is not valid JSON |
| 通过 | back | 荐片 | 191ms | 36/36 site entries have name/key and api |
| 通过 | back | my interface | 445ms | 2/2 site entries have name/key and api |
| 通过 | back | 1号VIP源 | 4626ms | 36/36 site entries have name/key and api |
| 通过 | back | 软件内置源 | 717ms | 90/90 site entries have name/key and api |
| 通过 | back | ok线路2 | 242ms | 1/1 site entries have name/key and api |
| 未通过 | back | 11号托管源 | 104ms | response is not valid JSON |
| 通过 | back | 摸鱼儿 | 549ms | 99/99 site entries have name/key and api |
| 未通过 | back | sss公用源 | 511ms | response is not valid JSON |
| 通过 | back | 牛儿 | 390ms | 97/97 site entries have name/key and api |
| 未通过 | back | 拾光 | 262ms | response is not valid JSON |
| 通过 | back | 神秘大佬 | 253ms | 152/152 site entries have name/key and api |
| 通过 | back | 潇洒Github备用 | 182ms | 111/111 site entries have name/key and api |
| 未通过 | back | 小苹果线路 | 169ms | HTTPError: HTTP Error 404: Not Found |
| 未通过 | back | 66号GitCode源 | 1257ms | HTTPError: HTTP Error 403: Forbidden |
| 通过 | back | 金鹰 | 7184ms | 106/106 site entries have name/key and api |

> 通过仅表示探测时接口可访问且配置结构符合基本 TVBox sites 格式，不保证具体影片、解析线路或播放源可用。
