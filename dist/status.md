# TVBox 接口探测状态

- 版本：**v2.5.0**
- 生成时间（UTC）：`2027-01-02T13:09:14Z`
- 严格通过：**17 / 38**
- 格式待确认：**0**

| 检测 | 分组 | 名称 | 耗时 | 结果说明 |
| --- | --- | --- | ---: | --- |
| 通过 | pref | 王二小 | 600ms | 99/99 site entries have name/key and api |
| 未通过 | pref | 菜妮丝 | 289ms | response is not valid JSON |
| 未通过 | pref | 饭太硬 | 10ms | UnicodeEncodeError: 'latin-1' codec can't encode characters in position 4-6: ordinal not i |
| 未通过 | pref | 肥猫 | 5ms | UnicodeEncodeError: 'latin-1' codec can't encode characters in position 0-1: ordinal not i |
| 未通过 | pref | 少儿频道 | 968ms | response is not valid JSON |
| 通过 | pref | 俊哥 | 977ms | 24/24 site entries have name/key and api |
| 通过 | pref | 小盒子 | 441ms | 123/123 site entries have name/key and api |
| 未通过 | pref | 4k云盘接口 | 221ms | URLError: <urlopen error [Errno -2] Name or service not known> |
| 未通过 | pref | 无意云 | 356ms | URLError: <urlopen error [Errno -2] Name or service not known> |
| 未通过 | pref | 欧歌接口 | 561ms | URLError: <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: Hostn |
| 未通过 | back | 小盒子4K | 232ms | response is not valid JSON |
| 通过 | back | 二月红接口 | 1666ms | 34/34 site entries have name/key and api |
| 未通过 | back | 欧歌免费 | 5ms | UnicodeEncodeError: 'ascii' codec can't encode characters in position 18-22: ordinal not i |
| 未通过 | back | 王二小接口 | 525ms | response is not valid JSON |
| 未通过 | back | 王二小放牛娃 | 419ms | response is not valid JSON |
| 通过 | back | 饭太硬 | 261ms | 49/49 site entries have name/key and api |
| 通过 | back | 潇洒 | 157ms | 106/106 site entries have name/key and api |
| 通过 | back | 牛二 | 593ms | 99/99 site entries have name/key and api |
| 未通过 | back | uuccc | 1000ms | response is not valid JSON |
| 未通过 | back | fmys | 1202ms | HTTPError: HTTP Error 404: Not Found |
| 未通过 | back | 饭太硬备用 | 404ms | response is not valid JSON |
| 未通过 | back | 新接口 | 2930ms | response is not valid JSON |
| 未通过 | back | ok线路1 | 101ms | response is not valid JSON |
| 通过 | back | 荐片 | 86ms | 36/36 site entries have name/key and api |
| 通过 | back | my interface | 609ms | 65/65 site entries have name/key and api |
| 通过 | back | 1号VIP源 | 2702ms | 37/37 site entries have name/key and api |
| 通过 | back | 软件内置源 | 653ms | 65/65 site entries have name/key and api |
| 通过 | back | ok线路2 | 93ms | 1/1 site entries have name/key and api |
| 未通过 | back | 11号托管源 | 34ms | response is not valid JSON |
| 通过 | back | 摸鱼儿 | 570ms | 100/100 site entries have name/key and api |
| 未通过 | back | sss公用源 | 691ms | response is not valid JSON |
| 通过 | back | 牛儿 | 437ms | 99/99 site entries have name/key and api |
| 未通过 | back | 拾光 | 146ms | response is not valid JSON |
| 通过 | back | 神秘大佬 | 129ms | 153/153 site entries have name/key and api |
| 通过 | back | 潇洒Github备用 | 77ms | 106/106 site entries have name/key and api |
| 未通过 | back | 小苹果线路 | 30ms | HTTPError: HTTP Error 404: Not Found |
| 未通过 | back | 66号GitCode源 | 1304ms | HTTPError: HTTP Error 418:  |
| 通过 | back | 金鹰 | 1436ms | 106/106 site entries have name/key and api |

> 通过仅表示探测时接口可访问且配置结构符合基本 TVBox sites 格式，不保证具体影片、解析线路或播放源可用。
