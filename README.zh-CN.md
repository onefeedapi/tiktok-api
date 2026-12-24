# TikTok 视频搜索 API 与点赞率比较

[English](README.en.md) · [OneFeedAPI](README.md)

样例 C 的 800 次播放带来 60 次点赞，点赞率为 7.5%。B 的播放量为零，无法计算比例。比较周报时保留分母，避免把少量播放的视频排在最前。

## 示例与结果核对

在仓库根目录运行。
```sh
python3 report.py
```
以下是 [样例输入](sample.json) 中的第一条记录。
```json
{
  "id": "demo-A",
  "metrics": {
    "views": 1500,
    "likes": 30
  }
}
```
脚本计算结果节选
```json
{
  "video": "demo-C",
  "url": null,
  "views": 800,
  "likes": 60,
  "like_rate_pct": 7.5
}
```

## 相关接口与参数

- [TikTok 视频搜索](https://onefeedapi.com/zh/apis/tiktok/videos/search/?utm_source=github&utm_medium=referral&utm_campaign=tiktok-api&utm_content=reference_zh)

仅使用已授权的公开数据。样例中的记录是虚构的。实时请求可能计费，翻页前请查看单次费用并设置预算。

[免费注册并领取试用额度](https://onefeedapi.com/console/?utm_source=github&utm_medium=referral&utm_campaign=tiktok-api&utm_content=guide_zh&capability=tiktok.videos.search) · [查看定价](https://onefeedapi.com/zh/pricing/?utm_source=github&utm_medium=referral&utm_campaign=tiktok-api&utm_content=guide_zh)
