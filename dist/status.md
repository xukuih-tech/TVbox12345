# TVBox 接口探测状态

- 版本：**v2.5.0**
- 生成时间（UTC）：`2027-01-02T05:05:10Z`
- 严格通过：**17 / 38**
- 格式待确认：**0**

| 检测 | 分组 | 名称 | 耗时 | 结果说明 |
| --- | --- | --- | ---: | --- |
| 通过 | pref | 王二小 | 431ms | 99/99 site entries have name/key and api |
| 未通过 | pref | 菜妮丝 | 274ms | response is not valid JSON |
| 未通过 | pref | 饭太硬 | 4ms | UnicodeEncodeError: 'latin-1' codec can't encode characters in position 4-6: ordinal not i |
| 未通过 | pref | 肥猫 | 4ms | UnicodeEncodeError: 'latin-1' codec can't encode characters in position 0-1: ordinal not i |
| 未通过 | pref | 少儿频道 | 616ms | response is not valid JSON |
| 通过 | pref | 俊哥 | 995ms | 24/24 site entries have name/key and api |
| 通过 | pref | 小盒子 | 473ms | 123/123 site entries have name/key and api |
| 未通过 | pref | 4k云盘接口 | 152ms | URLError: <urlopen error [Errno -2] Name or service not known> |
| 未通过 | pref | 无意云 | 314ms | URLError: <urlopen error [Errno -2] Name or service not known> |
| 未通过 | pref | 欧歌接口 | 574ms | URLError: <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: Hostn |
| 未通过 | back | 小盒子4K | 241ms | response is not valid JSON |
| 通过 | back | 二月红接口 | 2142ms | 34/34 site entries have name/key and api |
| 未通过 | back | 欧歌免费 | 4ms | UnicodeEncodeError: 'ascii' codec can't encode characters in position 18-22: ordinal not i |
| 未通过 | back | 王二小接口 | 813ms | response is not valid JSON |
| 未通过 | back | 王二小放牛娃 | 504ms | response is not valid JSON |
| 通过 | back | 饭太硬 | 130ms | 49/49 site entries have name/key and api |
| 通过 | back | 潇洒 | 105ms | 106/106 site entries have name/key and api |
| 通过 | back | 牛二 | 723ms | 99/99 site entries have name/key and api |
| 未通过 | back | uuccc | 1488ms | response is not valid JSON |
| 未通过 | back | fmys | 1142ms | HTTPError: HTTP Error 404: Not Found |
| 未通过 | back | 饭太硬备用 | 473ms | response is not valid JSON |
| 未通过 | back | 新接口 | 3221ms | response is not valid JSON |
| 未通过 | back | ok线路1 | 271ms | response is not valid JSON |
| 通过 | back | 荐片 | 174ms | 36/36 site entries have name/key and api |
| 通过 | back | my interface | 638ms | 65/65 site entries have name/key and api |
| 通过 | back | 1号VIP源 | 2827ms | 37/37 site entries have name/key and api |
| 通过 | back | 软件内置源 | 663ms | 65/65 site entries have name/key and api |
| 通过 | back | ok线路2 | 281ms | 1/1 site entries have name/key and api |
| 未通过 | back | 11号托管源 | 109ms | response is not valid JSON |
| 通过 | back | 摸鱼儿 | 559ms | 100/100 site entries have name/key and api |
| 未通过 | back | sss公用源 | 949ms | response is not valid JSON |
| 通过 | back | 牛儿 | 573ms | 99/99 site entries have name/key and api |
| 未通过 | back | 拾光 | 189ms | response is not valid JSON |
| 通过 | back | 神秘大佬 | 215ms | 153/153 site entries have name/key and api |
| 通过 | back | 潇洒Github备用 | 143ms | 106/106 site entries have name/key and api |
| 未通过 | back | 小苹果线路 | 143ms | HTTPError: HTTP Error 404: Not Found |
| 未通过 | back | 66号GitCode源 | 974ms | HTTPError: HTTP Error 418:  |
| 通过 | back | 金鹰 | 3415ms | 106/106 site entries have name/key and api |

> 通过仅表示探测时接口可访问且配置结构符合基本 TVBox sites 格式，不保证具体影片、解析线路或播放源可用。
