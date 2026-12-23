# TVBox 接口探测状态

- 版本：**v2.5.0**
- 生成时间（UTC）：`2026-12-23T22:38:11Z`
- 严格通过：**16 / 38**
- 格式待确认：**0**

| 检测 | 分组 | 名称 | 耗时 | 结果说明 |
| --- | --- | --- | ---: | --- |
| 通过 | pref | 王二小 | 412ms | 99/99 site entries have name/key and api |
| 未通过 | pref | 菜妮丝 | 124ms | response is not valid JSON |
| 未通过 | pref | 饭太硬 | 5ms | UnicodeEncodeError: 'latin-1' codec can't encode characters in position 4-6: ordinal not i |
| 未通过 | pref | 肥猫 | 5ms | UnicodeEncodeError: 'latin-1' codec can't encode characters in position 0-1: ordinal not i |
| 未通过 | pref | 少儿频道 | 965ms | response is not valid JSON |
| 通过 | pref | 俊哥 | 1122ms | 24/24 site entries have name/key and api |
| 未通过 | pref | 小盒子 | 431ms | response is not valid JSON |
| 未通过 | pref | 4k云盘接口 | 164ms | URLError: <urlopen error [Errno -2] Name or service not known> |
| 未通过 | pref | 无意云 | 716ms | URLError: <urlopen error [Errno -2] Name or service not known> |
| 未通过 | pref | 欧歌接口 | 486ms | URLError: <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: Hostn |
| 未通过 | back | 小盒子4K | 123ms | response is not valid JSON |
| 通过 | back | 二月红接口 | 1670ms | 34/34 site entries have name/key and api |
| 未通过 | back | 欧歌免费 | 5ms | UnicodeEncodeError: 'ascii' codec can't encode characters in position 18-22: ordinal not i |
| 未通过 | back | 王二小接口 | 699ms | response is not valid JSON |
| 未通过 | back | 王二小放牛娃 | 307ms | response is not valid JSON |
| 通过 | back | 饭太硬 | 180ms | 49/49 site entries have name/key and api |
| 通过 | back | 潇洒 | 94ms | 110/110 site entries have name/key and api |
| 通过 | back | 牛二 | 616ms | 99/99 site entries have name/key and api |
| 未通过 | back | uuccc | 1052ms | response is not valid JSON |
| 未通过 | back | fmys | 1611ms | HTTPError: HTTP Error 404: Not Found |
| 未通过 | back | 饭太硬备用 | 624ms | response is not valid JSON |
| 未通过 | back | 新接口 | 2485ms | response is not valid JSON |
| 未通过 | back | ok线路1 | 310ms | response is not valid JSON |
| 通过 | back | 荐片 | 164ms | 36/36 site entries have name/key and api |
| 通过 | back | my interface | 382ms | 2/2 site entries have name/key and api |
| 通过 | back | 1号VIP源 | 1563ms | 37/37 site entries have name/key and api |
| 通过 | back | 软件内置源 | 617ms | 90/90 site entries have name/key and api |
| 通过 | back | ok线路2 | 317ms | 1/1 site entries have name/key and api |
| 未通过 | back | 11号托管源 | 66ms | response is not valid JSON |
| 通过 | back | 摸鱼儿 | 673ms | 101/101 site entries have name/key and api |
| 未通过 | back | sss公用源 | 876ms | response is not valid JSON |
| 通过 | back | 牛儿 | 348ms | 99/99 site entries have name/key and api |
| 未通过 | back | 拾光 | 167ms | response is not valid JSON |
| 通过 | back | 神秘大佬 | 448ms | 152/152 site entries have name/key and api |
| 通过 | back | 潇洒Github备用 | 198ms | 110/110 site entries have name/key and api |
| 未通过 | back | 小苹果线路 | 205ms | HTTPError: HTTP Error 404: Not Found |
| 未通过 | back | 66号GitCode源 | 1290ms | HTTPError: HTTP Error 418:  |
| 通过 | back | 金鹰 | 1968ms | 106/106 site entries have name/key and api |

> 通过仅表示探测时接口可访问且配置结构符合基本 TVBox sites 格式，不保证具体影片、解析线路或播放源可用。
