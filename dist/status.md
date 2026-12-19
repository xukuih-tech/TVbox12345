# TVBox 接口探测状态

- 版本：**v2.5.0**
- 生成时间（UTC）：`2026-12-19T04:08:34Z`
- 严格通过：**16 / 38**
- 格式待确认：**0**

| 检测 | 分组 | 名称 | 耗时 | 结果说明 |
| --- | --- | --- | ---: | --- |
| 通过 | pref | 王二小 | 777ms | 97/97 site entries have name/key and api |
| 未通过 | pref | 菜妮丝 | 493ms | response is not valid JSON |
| 未通过 | pref | 饭太硬 | 6ms | UnicodeEncodeError: 'latin-1' codec can't encode characters in position 4-6: ordinal not i |
| 未通过 | pref | 肥猫 | 10ms | UnicodeEncodeError: 'latin-1' codec can't encode characters in position 0-1: ordinal not i |
| 未通过 | pref | 少儿频道 | 832ms | response is not valid JSON |
| 通过 | pref | 俊哥 | 2864ms | 24/24 site entries have name/key and api |
| 未通过 | pref | 小盒子 | 545ms | response is not valid JSON |
| 未通过 | pref | 4k云盘接口 | 305ms | URLError: <urlopen error [Errno -2] Name or service not known> |
| 未通过 | pref | 无意云 | 855ms | URLError: <urlopen error [Errno -2] Name or service not known> |
| 未通过 | pref | 欧歌接口 | 579ms | URLError: <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: Hostn |
| 未通过 | back | 小盒子4K | 442ms | response is not valid JSON |
| 通过 | back | 二月红接口 | 1999ms | 34/34 site entries have name/key and api |
| 未通过 | back | 欧歌免费 | 5ms | UnicodeEncodeError: 'ascii' codec can't encode characters in position 18-22: ordinal not i |
| 未通过 | back | 王二小接口 | 580ms | response is not valid JSON |
| 未通过 | back | 王二小放牛娃 | 510ms | response is not valid JSON |
| 通过 | back | 饭太硬 | 309ms | 49/49 site entries have name/key and api |
| 通过 | back | 潇洒 | 83ms | 111/111 site entries have name/key and api |
| 通过 | back | 牛二 | 837ms | 97/97 site entries have name/key and api |
| 未通过 | back | uuccc | 393ms | ConnectionResetError: [Errno 104] Connection reset by peer |
| 未通过 | back | fmys | 2297ms | HTTPError: HTTP Error 404: Not Found |
| 未通过 | back | 饭太硬备用 | 705ms | response is not valid JSON |
| 未通过 | back | 新接口 | 1827ms | response is not valid JSON |
| 未通过 | back | ok线路1 | 316ms | response is not valid JSON |
| 通过 | back | 荐片 | 98ms | 36/36 site entries have name/key and api |
| 通过 | back | my interface | 1267ms | 2/2 site entries have name/key and api |
| 通过 | back | 1号VIP源 | 1938ms | 37/37 site entries have name/key and api |
| 通过 | back | 软件内置源 | 747ms | 90/90 site entries have name/key and api |
| 通过 | back | ok线路2 | 88ms | 1/1 site entries have name/key and api |
| 未通过 | back | 11号托管源 | 44ms | response is not valid JSON |
| 通过 | back | 摸鱼儿 | 1393ms | 101/101 site entries have name/key and api |
| 未通过 | back | sss公用源 | 2991ms | response is not valid JSON |
| 通过 | back | 牛儿 | 661ms | 97/97 site entries have name/key and api |
| 未通过 | back | 拾光 | 135ms | response is not valid JSON |
| 通过 | back | 神秘大佬 | 128ms | 153/153 site entries have name/key and api |
| 通过 | back | 潇洒Github备用 | 175ms | 111/111 site entries have name/key and api |
| 未通过 | back | 小苹果线路 | 91ms | HTTPError: HTTP Error 404: Not Found |
| 未通过 | back | 66号GitCode源 | 1503ms | HTTPError: HTTP Error 418:  |
| 通过 | back | 金鹰 | 2142ms | 106/106 site entries have name/key and api |

> 通过仅表示探测时接口可访问且配置结构符合基本 TVBox sites 格式，不保证具体影片、解析线路或播放源可用。
