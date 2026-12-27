# TVBox 接口探测状态

- 版本：**v2.5.0**
- 生成时间（UTC）：`2026-12-27T21:56:18Z`
- 严格通过：**17 / 38**
- 格式待确认：**0**

| 检测 | 分组 | 名称 | 耗时 | 结果说明 |
| --- | --- | --- | ---: | --- |
| 通过 | pref | 王二小 | 529ms | 99/99 site entries have name/key and api |
| 未通过 | pref | 菜妮丝 | 250ms | response is not valid JSON |
| 未通过 | pref | 饭太硬 | 7ms | UnicodeEncodeError: 'latin-1' codec can't encode characters in position 4-6: ordinal not i |
| 未通过 | pref | 肥猫 | 5ms | UnicodeEncodeError: 'latin-1' codec can't encode characters in position 0-1: ordinal not i |
| 未通过 | pref | 少儿频道 | 461ms | response is not valid JSON |
| 通过 | pref | 俊哥 | 1016ms | 24/24 site entries have name/key and api |
| 通过 | pref | 小盒子 | 400ms | 123/123 site entries have name/key and api |
| 未通过 | pref | 4k云盘接口 | 136ms | URLError: <urlopen error [Errno -2] Name or service not known> |
| 未通过 | pref | 无意云 | 884ms | URLError: <urlopen error [Errno -2] Name or service not known> |
| 未通过 | pref | 欧歌接口 | 1587ms | URLError: <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: Hostn |
| 未通过 | back | 小盒子4K | 209ms | response is not valid JSON |
| 通过 | back | 二月红接口 | 1899ms | 34/34 site entries have name/key and api |
| 未通过 | back | 欧歌免费 | 5ms | UnicodeEncodeError: 'ascii' codec can't encode characters in position 18-22: ordinal not i |
| 未通过 | back | 王二小接口 | 790ms | response is not valid JSON |
| 未通过 | back | 王二小放牛娃 | 486ms | response is not valid JSON |
| 通过 | back | 饭太硬 | 231ms | 49/49 site entries have name/key and api |
| 通过 | back | 潇洒 | 106ms | 111/111 site entries have name/key and api |
| 通过 | back | 牛二 | 650ms | 99/99 site entries have name/key and api |
| 未通过 | back | uuccc | 1208ms | response is not valid JSON |
| 未通过 | back | fmys | 1586ms | HTTPError: HTTP Error 404: Not Found |
| 未通过 | back | 饭太硬备用 | 633ms | response is not valid JSON |
| 未通过 | back | 新接口 | 1976ms | response is not valid JSON |
| 未通过 | back | ok线路1 | 100ms | response is not valid JSON |
| 通过 | back | 荐片 | 149ms | 36/36 site entries have name/key and api |
| 通过 | back | my interface | 659ms | 65/65 site entries have name/key and api |
| 通过 | back | 1号VIP源 | 1794ms | 37/37 site entries have name/key and api |
| 通过 | back | 软件内置源 | 696ms | 65/65 site entries have name/key and api |
| 通过 | back | ok线路2 | 193ms | 1/1 site entries have name/key and api |
| 未通过 | back | 11号托管源 | 62ms | response is not valid JSON |
| 通过 | back | 摸鱼儿 | 765ms | 100/100 site entries have name/key and api |
| 未通过 | back | sss公用源 | 623ms | response is not valid JSON |
| 通过 | back | 牛儿 | 549ms | 99/99 site entries have name/key and api |
| 未通过 | back | 拾光 | 181ms | response is not valid JSON |
| 通过 | back | 神秘大佬 | 181ms | 153/153 site entries have name/key and api |
| 通过 | back | 潇洒Github备用 | 155ms | 111/111 site entries have name/key and api |
| 未通过 | back | 小苹果线路 | 75ms | HTTPError: HTTP Error 404: Not Found |
| 未通过 | back | 66号GitCode源 | 1299ms | HTTPError: HTTP Error 403: Forbidden |
| 通过 | back | 金鹰 | 1558ms | 106/106 site entries have name/key and api |

> 通过仅表示探测时接口可访问且配置结构符合基本 TVBox sites 格式，不保证具体影片、解析线路或播放源可用。
