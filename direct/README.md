# 自建直接播放地址库 v2.0

这里只登记你自己拥有或明确获准使用的媒体播放地址。不会自动抓取第三方影视站、绕过登录/付费墙或提取受保护内容。

## 添加地址

编辑 `direct/sources.json`，在 `streams` 数组中添加对象：

```json
{
  "id": "live-001",
  "name": "示例频道",
  "category": "live",
  "kind": "m3u8",
  "url": "https://your-authorized-domain.example/live/index.m3u8",
  "authorized": true
}
```

字段说明：
- `id`：唯一编号。
- `name`：显示名称。
- `category`：直播使用 `live`，点播文件使用 `video`。
- `kind`：可写 `m3u8`、`mp4`、`mpd` 或 `auto`。
- `url`：直接媒体地址，不是影视站首页或 JSON 搜索接口。
- `authorized`：必须明确设置为 `true` 才会参与检测和输出。

## 自动生成文件

- `dist/direct-live.m3u`：检测通过的直播 M3U 列表。
- `dist/direct-tvbox.json`：TVBox 直播配置入口。
- `dist/direct-media.json`：检测通过的直接媒体地址目录。
- `dist/direct-health.json`：检测状态和错误原因。

GitHub Actions 每 6 小时检测一次，也可在 Actions 页面手动运行。

## 当前版本边界

v2.0 先完成直接地址登记、基础连通性/格式检测和直播 M3U 输出。MP4/HLS/DASH 点播地址会进入媒体目录；TVBox 的电影/电视剧搜索、详情和播放 API 需要下一阶段单独实现，不能把一个 MP4 清单冒充完整的 VOD 接口。

检测只能确认测试时能够访问并识别格式，不保证播放设备、地区、令牌时效或版权授权状态。
