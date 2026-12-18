# TVBox 接口探测状态

- 版本：**v2.5.0**
- 生成时间（UTC）：`2026-12-18T04:14:49Z`
- 严格通过：**16 / 38**
- 格式待确认：**0**

| 检测 | 分组 | 名称 | 耗时 | 结果说明 |
| --- | --- | --- | ---: | --- |
| 通过 | pref | 王二小 | 850ms | 97/97 site entries have name/key and api |
| 未通过 | pref | 菜妮丝 | 405ms | response is not valid JSON |
| 未通过 | pref | 饭太硬 | 4ms | UnicodeEncodeError: 'latin-1' codec can't encode characters in position 4-6: ordinal not i |
| 未通过 | pref | 肥猫 | 3ms | UnicodeEncodeError: 'latin-1' codec can't encode characters in position 0-1: ordinal not i |
| 未通过 | pref | 少儿频道 | 786ms | response is not valid JSON |
| 通过 | pref | 俊哥 | 1031ms | 24/24 site entries have name/key and api |
| 未通过 | pref | 小盒子 | 383ms | response is not valid JSON |
| 未通过 | pref | 4k云盘接口 | 22ms | URLError: <urlopen error [Errno -2] Name or service not known> |
| 未通过 | pref | 无意云 | 725ms | URLError: <urlopen error [Errno -2] Name or service not known> |
| 未通过 | pref | 欧歌接口 | 678ms | URLError: <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: Hostn |
| 未通过 | back | 小盒子4K | 205ms | response is not valid JSON |
| 通过 | back | 二月红接口 | 2309ms | 34/34 site entries have name/key and api |
| 未通过 | back | 欧歌免费 | 3ms | UnicodeEncodeError: 'ascii' codec can't encode characters in position 18-22: ordinal not i |
| 未通过 | back | 王二小接口 | 12431ms | URLError: <urlopen error [Errno 101] Network is unreachable> |
| 未通过 | back | 王二小放牛娃 | 14578ms | TimeoutError: timed out |
| 通过 | back | 饭太硬 | 286ms | 49/49 site entries have name/key and api |
| 通过 | back | 潇洒 | 70ms | 111/111 site entries have name/key and api |
| 通过 | back | 牛二 | 752ms | 97/97 site entries have name/key and api |
| 未通过 | back | uuccc | 834ms | response is not valid JSON |
| 未通过 | back | fmys | 1439ms | HTTPError: HTTP Error 404: Not Found |
| 未通过 | back | 饭太硬备用 | 272ms | response is not valid JSON |
| 未通过 | back | 新接口 | 3336ms | response is not valid JSON |
| 未通过 | back | ok线路1 | 289ms | response is not valid JSON |
| 通过 | back | 荐片 | 102ms | 36/36 site entries have name/key and api |
| 通过 | back | my interface | 469ms | 2/2 site entries have name/key and api |
| 通过 | back | 1号VIP源 | 2656ms | 36/36 site entries have name/key and api |
| 通过 | back | 软件内置源 | 736ms | 90/90 site entries have name/key and api |
| 通过 | back | ok线路2 | 125ms | 1/1 site entries have name/key and api |
| 未通过 | back | 11号托管源 | 370ms | response is not valid JSON |
| 通过 | back | 摸鱼儿 | 768ms | 101/101 site entries have name/key and api |
| 未通过 | back | sss公用源 | 323ms | response is not valid JSON |
| 通过 | back | 牛儿 | 285ms | 97/97 site entries have name/key and api |
| 未通过 | back | 拾光 | 65ms | response is not valid JSON |
| 通过 | back | 神秘大佬 | 95ms | 153/153 site entries have name/key and api |
| 通过 | back | 潇洒Github备用 | 117ms | 111/111 site entries have name/key and api |
| 未通过 | back | 小苹果线路 | 19ms | HTTPError: HTTP Error 404: Not Found |
| 未通过 | back | 66号GitCode源 | 1963ms | HTTPError: HTTP Error 418:  |
| 通过 | back | 金鹰 | 4260ms | 106/106 site entries have name/key and api |

> 通过仅表示探测时接口可访问且配置结构符合基本 TVBox sites 格式，不保证具体影片、解析线路或播放源可用。
