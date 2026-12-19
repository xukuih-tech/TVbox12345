# TVBox 接口探测状态

- 版本：**v2.5.0**
- 生成时间（UTC）：`2026-12-19T16:37:49Z`
- 严格通过：**16 / 38**
- 格式待确认：**0**

| 检测 | 分组 | 名称 | 耗时 | 结果说明 |
| --- | --- | --- | ---: | --- |
| 通过 | pref | 王二小 | 482ms | 97/97 site entries have name/key and api |
| 未通过 | pref | 菜妮丝 | 296ms | response is not valid JSON |
| 未通过 | pref | 饭太硬 | 3ms | UnicodeEncodeError: 'latin-1' codec can't encode characters in position 4-6: ordinal not i |
| 未通过 | pref | 肥猫 | 2ms | UnicodeEncodeError: 'latin-1' codec can't encode characters in position 0-1: ordinal not i |
| 未通过 | pref | 少儿频道 | 773ms | response is not valid JSON |
| 通过 | pref | 俊哥 | 1031ms | 24/24 site entries have name/key and api |
| 未通过 | pref | 小盒子 | 388ms | response is not valid JSON |
| 未通过 | pref | 4k云盘接口 | 219ms | URLError: <urlopen error [Errno -2] Name or service not known> |
| 未通过 | pref | 无意云 | 954ms | URLError: <urlopen error [Errno -2] Name or service not known> |
| 未通过 | pref | 欧歌接口 | 570ms | URLError: <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: Hostn |
| 未通过 | back | 小盒子4K | 247ms | response is not valid JSON |
| 通过 | back | 二月红接口 | 2593ms | 34/34 site entries have name/key and api |
| 未通过 | back | 欧歌免费 | 3ms | UnicodeEncodeError: 'ascii' codec can't encode characters in position 18-22: ordinal not i |
| 未通过 | back | 王二小接口 | 839ms | response is not valid JSON |
| 未通过 | back | 王二小放牛娃 | 614ms | response is not valid JSON |
| 通过 | back | 饭太硬 | 194ms | 49/49 site entries have name/key and api |
| 通过 | back | 潇洒 | 116ms | 111/111 site entries have name/key and api |
| 通过 | back | 牛二 | 589ms | 97/97 site entries have name/key and api |
| 未通过 | back | uuccc | 12297ms | TimeoutError: timed out |
| 未通过 | back | fmys | 1646ms | HTTPError: HTTP Error 404: Not Found |
| 未通过 | back | 饭太硬备用 | 499ms | response is not valid JSON |
| 未通过 | back | 新接口 | 3785ms | response is not valid JSON |
| 未通过 | back | ok线路1 | 302ms | response is not valid JSON |
| 通过 | back | 荐片 | 151ms | 36/36 site entries have name/key and api |
| 通过 | back | my interface | 439ms | 2/2 site entries have name/key and api |
| 通过 | back | 1号VIP源 | 1515ms | 37/37 site entries have name/key and api |
| 通过 | back | 软件内置源 | 677ms | 90/90 site entries have name/key and api |
| 通过 | back | ok线路2 | 215ms | 1/1 site entries have name/key and api |
| 未通过 | back | 11号托管源 | 230ms | response is not valid JSON |
| 通过 | back | 摸鱼儿 | 398ms | 101/101 site entries have name/key and api |
| 未通过 | back | sss公用源 | 475ms | response is not valid JSON |
| 通过 | back | 牛儿 | 558ms | 97/97 site entries have name/key and api |
| 未通过 | back | 拾光 | 203ms | response is not valid JSON |
| 通过 | back | 神秘大佬 | 275ms | 153/153 site entries have name/key and api |
| 通过 | back | 潇洒Github备用 | 156ms | 111/111 site entries have name/key and api |
| 未通过 | back | 小苹果线路 | 153ms | HTTPError: HTTP Error 404: Not Found |
| 未通过 | back | 66号GitCode源 | 1244ms | HTTPError: HTTP Error 418:  |
| 通过 | back | 金鹰 | 1892ms | 106/106 site entries have name/key and api |

> 通过仅表示探测时接口可访问且配置结构符合基本 TVBox sites 格式，不保证具体影片、解析线路或播放源可用。
