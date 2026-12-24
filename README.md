# TikTok 视频搜索 API 与点赞率比较 · TikTok video search API and like rates

[中文教程](README.zh-CN.md) · [English guide](README.en.md)

[免费注册并领取试用额度](https://onefeedapi.com/console/?utm_source=github&utm_medium=referral&utm_campaign=tiktok-api&utm_content=readme_zh&capability=tiktok.videos.search) · [查看定价](https://onefeedapi.com/zh/pricing/?utm_source=github&utm_medium=referral&utm_campaign=tiktok-api&utm_content=readme_zh) · [Sign up for trial credit](https://onefeedapi.com/en/console/?utm_source=github&utm_medium=referral&utm_campaign=tiktok-api&utm_content=readme_en&capability=tiktok.videos.search) · [Pricing](https://onefeedapi.com/pricing/?utm_source=github&utm_medium=referral&utm_campaign=tiktok-api&utm_content=readme_en)

| 中文接口文档 | API reference |
|---|---|
| [TikTok 视频搜索](https://onefeedapi.com/zh/apis/tiktok/videos/search/?utm_source=github&utm_medium=referral&utm_campaign=tiktok-api&utm_content=reference_zh) | [TikTok video search](https://onefeedapi.com/apis/tiktok/videos/search/?utm_source=github&utm_medium=referral&utm_campaign=tiktok-api&utm_content=reference_en) |

Which recent videos earned more likes per view? Search one page of TikTok videos posted in the last week, then compare likes divided by views. This sample ranks the returned page only. It cannot estimate unique viewers or a platform-wide trend.

按关键词查近一周发布的 TikTok 视频，在单页内按点赞率排序。缺少点赞数、缺少播放量或播放量为零时显示 null。样例中 C 的播放量低于 A，点赞率却更高，分别为 7.5% 和 2%。

[API reference](https://onefeedapi.com/apis/tiktok/videos/search/?utm_source=github&utm_medium=referral&utm_campaign=tiktok-api) · [中文文档](https://onefeedapi.com/zh/apis/tiktok/videos/search/?utm_source=github&utm_medium=referral&utm_campaign=tiktok-api)

## Offline · 免费离线示例

Python 3.9+. Uses synthetic data by default. No API key needed.

```sh
git clone https://github.com/onefeedapi/tiktok-api.git
cd tiktok-api
python3 report.py
python3 -m unittest
```

To analyze an existing response, run `python3 report.py --input response.json`. The script reads `data.items[].metrics.likes` and `metrics.views`.

## Optional paid search · 可选付费查询

Install the [Python SDK](https://github.com/onefeedapi/onefeedapi-python) and set ONEFEED_API_KEY in your local secret manager. Review current pricing first. The example allows up to USD 0.02 per run. Successful empty pages may use credits. Failed requests are free. Each new run uses a new idempotency key.

```sh
python3 -m pip install onefeedapi
python3 report.py --live "coffee" --max-price 0.02
```

实际查询使用 GET /v1/tiktok/videos/search，按最新发布排序，只取一页。即使 has_more 为真也不会自动翻页。重复运行会发起新请求，失败请求不扣费，成功返回空列表可能计费。请勿把密钥提交到仓库。

**[TikTok 周度比较](https://onefeedapi.com/apis/tiktok/videos/search/?utm_source=github&utm_medium=referral&utm_campaign=tiktok-api&utm_content=field_note)**

在周三做报告时，先标记本周只有三天。按相同天数比较两周，并保留每周样本量。

Flag incomplete weeks and compare the same weekdays before drawing conclusions.
