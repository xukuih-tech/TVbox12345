# TVBox 接口探测状态

- 版本：**v2.5.0**
- 生成时间（UTC）：`2026-12-28T15:44:36Z`
- 严格通过：**17 / 38**
- 格式待确认：**0**

| 检测 | 分组 | 名称 | 耗时 | 结果说明 |
| --- | --- | --- | ---: | --- |
| 通过 | pref | 王二小 | 484ms | 99/99 site entries have name/key and api |
| 未通过 | pref | 菜妮丝 | 318ms | response is not valid JSON |
| 未通过 | pref | 饭太硬 | 4ms | UnicodeEncodeError: 'latin-1' codec can't encode characters in position 4-6: ordinal not i |
| 未通过 | pref | 肥猫 | 3ms | UnicodeEncodeError: 'latin-1' codec can't encode characters in position 0-1: ordinal not i |
| 未通过 | pref | 少儿频道 | 869ms | response is not valid JSON |
| 通过 | pref | 俊哥 | 1260ms | 24/24 site entries have name/key and api |
| 通过 | pref | 小盒子 | 494ms | 123/123 site entries have name/key and api |
| 未通过 | pref | 4k云盘接口 | 566ms | URLError: <urlopen error [Errno -2] Name or service not known> |
| 未通过 | pref | 无意云 | 882ms | URLError: <urlopen error [Errno -2] Name or service not known> |
| 未通过 | pref | 欧歌接口 | 660ms | URLError: <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: Hostn |
| 未通过 | back | 小盒子4K | 245ms | response is not valid JSON |
| 通过 | back | 二月红接口 | 3920ms | 34/34 site entries have name/key and api |
| 未通过 | back | 欧歌免费 | 4ms | UnicodeEncodeError: 'ascii' codec can't encode characters in position 18-22: ordinal not i |
| 未通过 | back | 王二小接口 | 901ms | response is not valid JSON |
| 未通过 | back | 王二小放牛娃 | 773ms | response is not valid JSON |
| 通过 | back | 饭太硬 | 307ms | 49/49 site entries have name/key and api |
| 通过 | back | 潇洒 | 147ms | 111/111 site entries have name/key and api |
| 通过 | back | 牛二 | 1106ms | 99/99 site entries have name/key and api |
| 未通过 | back | uuccc | 12078ms | URLError: <urlopen error timed out> |
| 未通过 | back | fmys | 1517ms | HTTPError: HTTP Error 404: Not Found |
| 未通过 | back | 饭太硬备用 | 764ms | response is not valid JSON |
| 未通过 | back | 新接口 | 2856ms | response is not valid JSON |
| 未通过 | back | ok线路1 | 274ms | response is not valid JSON |
| 通过 | back | 荐片 | 173ms | 36/36 site entries have name/key and api |
| 通过 | back | my interface | 649ms | 65/65 site entries have name/key and api |
| 通过 | back | 1号VIP源 | 2206ms | 37/37 site entries have name/key and api |
| 通过 | back | 软件内置源 | 658ms | 65/65 site entries have name/key and api |
| 通过 | back | ok线路2 | 293ms | 1/1 site entries have name/key and api |
| 未通过 | back | 11号托管源 | 122ms | response is not valid JSON |
| 通过 | back | 摸鱼儿 | 506ms | 100/100 site entries have name/key and api |
| 未通过 | back | sss公用源 | 820ms | response is not valid JSON |
| 通过 | back | 牛儿 | 700ms | 99/99 site entries have name/key and api |
| 未通过 | back | 拾光 | 266ms | response is not valid JSON |
| 通过 | back | 神秘大佬 | 230ms | 153/153 site entries have name/key and api |
| 通过 | back | 潇洒Github备用 | 186ms | 111/111 site entries have name/key and api |
| 未通过 | back | 小苹果线路 | 133ms | HTTPError: HTTP Error 404: Not Found |
| 未通过 | back | 66号GitCode源 | 1515ms | HTTPError: HTTP Error 403: Forbidden |
| 通过 | back | 金鹰 | 2423ms | 106/106 site entries have name/key and api |

> 通过仅表示探测时接口可访问且配置结构符合基本 TVBox sites 格式，不保证具体影片、解析线路或播放源可用。
