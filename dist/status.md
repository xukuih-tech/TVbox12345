# TVBox 接口探测状态

- 版本：**v2.5.0**
- 生成时间（UTC）：`2026-12-26T12:33:29Z`
- 严格通过：**16 / 38**
- 格式待确认：**0**

| 检测 | 分组 | 名称 | 耗时 | 结果说明 |
| --- | --- | --- | ---: | --- |
| 通过 | pref | 王二小 | 700ms | 99/99 site entries have name/key and api |
| 未通过 | pref | 菜妮丝 | 110ms | response is not valid JSON |
| 未通过 | pref | 饭太硬 | 4ms | UnicodeEncodeError: 'latin-1' codec can't encode characters in position 4-6: ordinal not i |
| 未通过 | pref | 肥猫 | 3ms | UnicodeEncodeError: 'latin-1' codec can't encode characters in position 0-1: ordinal not i |
| 未通过 | pref | 少儿频道 | 494ms | response is not valid JSON |
| 通过 | pref | 俊哥 | 2158ms | 24/24 site entries have name/key and api |
| 未通过 | pref | 小盒子 | 138ms | response is not valid JSON |
| 未通过 | pref | 4k云盘接口 | 170ms | URLError: <urlopen error [Errno -2] Name or service not known> |
| 未通过 | pref | 无意云 | 930ms | URLError: <urlopen error [Errno -2] Name or service not known> |
| 未通过 | pref | 欧歌接口 | 583ms | URLError: <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: Hostn |
| 未通过 | back | 小盒子4K | 80ms | response is not valid JSON |
| 通过 | back | 二月红接口 | 1993ms | 34/34 site entries have name/key and api |
| 未通过 | back | 欧歌免费 | 4ms | UnicodeEncodeError: 'ascii' codec can't encode characters in position 18-22: ordinal not i |
| 未通过 | back | 王二小接口 | 920ms | response is not valid JSON |
| 未通过 | back | 王二小放牛娃 | 326ms | response is not valid JSON |
| 通过 | back | 饭太硬 | 154ms | 49/49 site entries have name/key and api |
| 通过 | back | 潇洒 | 82ms | 112/112 site entries have name/key and api |
| 通过 | back | 牛二 | 549ms | 99/99 site entries have name/key and api |
| 未通过 | back | uuccc | 798ms | response is not valid JSON |
| 未通过 | back | fmys | 1373ms | HTTPError: HTTP Error 404: Not Found |
| 未通过 | back | 饭太硬备用 | 330ms | response is not valid JSON |
| 未通过 | back | 新接口 | 2079ms | response is not valid JSON |
| 未通过 | back | ok线路1 | 306ms | response is not valid JSON |
| 通过 | back | 荐片 | 103ms | 36/36 site entries have name/key and api |
| 通过 | back | my interface | 655ms | 65/65 site entries have name/key and api |
| 通过 | back | 1号VIP源 | 1678ms | 37/37 site entries have name/key and api |
| 通过 | back | 软件内置源 | 603ms | 65/65 site entries have name/key and api |
| 通过 | back | ok线路2 | 305ms | 1/1 site entries have name/key and api |
| 未通过 | back | 11号托管源 | 50ms | response is not valid JSON |
| 通过 | back | 摸鱼儿 | 452ms | 101/101 site entries have name/key and api |
| 未通过 | back | sss公用源 | 505ms | response is not valid JSON |
| 通过 | back | 牛儿 | 313ms | 99/99 site entries have name/key and api |
| 未通过 | back | 拾光 | 115ms | response is not valid JSON |
| 通过 | back | 神秘大佬 | 103ms | 154/154 site entries have name/key and api |
| 通过 | back | 潇洒Github备用 | 60ms | 112/112 site entries have name/key and api |
| 未通过 | back | 小苹果线路 | 191ms | HTTPError: HTTP Error 404: Not Found |
| 未通过 | back | 66号GitCode源 | 1082ms | HTTPError: HTTP Error 418:  |
| 通过 | back | 金鹰 | 1623ms | 106/106 site entries have name/key and api |

> 通过仅表示探测时接口可访问且配置结构符合基本 TVBox sites 格式，不保证具体影片、解析线路或播放源可用。
