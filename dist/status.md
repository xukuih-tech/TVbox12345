# TVBox 接口探测状态

- 版本：**v2.5.0**
- 生成时间（UTC）：`2026-12-18T12:05:57Z`
- 严格通过：**16 / 38**
- 格式待确认：**0**

| 检测 | 分组 | 名称 | 耗时 | 结果说明 |
| --- | --- | --- | ---: | --- |
| 通过 | pref | 王二小 | 299ms | 97/97 site entries have name/key and api |
| 未通过 | pref | 菜妮丝 | 124ms | response is not valid JSON |
| 未通过 | pref | 饭太硬 | 11ms | UnicodeEncodeError: 'latin-1' codec can't encode characters in position 4-6: ordinal not i |
| 未通过 | pref | 肥猫 | 5ms | UnicodeEncodeError: 'latin-1' codec can't encode characters in position 0-1: ordinal not i |
| 未通过 | pref | 少儿频道 | 688ms | HTTPError: HTTP Error 429: Too Many Requests |
| 通过 | pref | 俊哥 | 1897ms | 24/24 site entries have name/key and api |
| 未通过 | pref | 小盒子 | 51ms | response is not valid JSON |
| 未通过 | pref | 4k云盘接口 | 371ms | URLError: <urlopen error [Errno -2] Name or service not known> |
| 未通过 | pref | 无意云 | 345ms | URLError: <urlopen error [Errno -2] Name or service not known> |
| 未通过 | pref | 欧歌接口 | 551ms | URLError: <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: Hostn |
| 未通过 | back | 小盒子4K | 31ms | response is not valid JSON |
| 通过 | back | 二月红接口 | 5181ms | 34/34 site entries have name/key and api |
| 未通过 | back | 欧歌免费 | 5ms | UnicodeEncodeError: 'ascii' codec can't encode characters in position 18-22: ordinal not i |
| 未通过 | back | 王二小接口 | 873ms | response is not valid JSON |
| 未通过 | back | 王二小放牛娃 | 567ms | response is not valid JSON |
| 通过 | back | 饭太硬 | 101ms | 49/49 site entries have name/key and api |
| 通过 | back | 潇洒 | 65ms | 111/111 site entries have name/key and api |
| 通过 | back | 牛二 | 309ms | 97/97 site entries have name/key and api |
| 未通过 | back | uuccc | 237ms | ConnectionResetError: [Errno 104] Connection reset by peer |
| 未通过 | back | fmys | 1320ms | HTTPError: HTTP Error 404: Not Found |
| 未通过 | back | 饭太硬备用 | 352ms | response is not valid JSON |
| 未通过 | back | 新接口 | 2771ms | response is not valid JSON |
| 未通过 | back | ok线路1 | 407ms | response is not valid JSON |
| 通过 | back | 荐片 | 80ms | 36/36 site entries have name/key and api |
| 通过 | back | my interface | 430ms | 2/2 site entries have name/key and api |
| 通过 | back | 1号VIP源 | 2375ms | 36/36 site entries have name/key and api |
| 通过 | back | 软件内置源 | 612ms | 90/90 site entries have name/key and api |
| 通过 | back | ok线路2 | 167ms | 1/1 site entries have name/key and api |
| 未通过 | back | 11号托管源 | 24ms | response is not valid JSON |
| 通过 | back | 摸鱼儿 | 313ms | 101/101 site entries have name/key and api |
| 未通过 | back | sss公用源 | 633ms | response is not valid JSON |
| 通过 | back | 牛儿 | 345ms | 97/97 site entries have name/key and api |
| 未通过 | back | 拾光 | 98ms | response is not valid JSON |
| 通过 | back | 神秘大佬 | 174ms | 153/153 site entries have name/key and api |
| 通过 | back | 潇洒Github备用 | 151ms | 111/111 site entries have name/key and api |
| 未通过 | back | 小苹果线路 | 234ms | HTTPError: HTTP Error 404: Not Found |
| 未通过 | back | 66号GitCode源 | 1129ms | HTTPError: HTTP Error 403: Forbidden |
| 通过 | back | 金鹰 | 4620ms | 106/106 site entries have name/key and api |

> 通过仅表示探测时接口可访问且配置结构符合基本 TVBox sites 格式，不保证具体影片、解析线路或播放源可用。
