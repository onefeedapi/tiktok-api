# TikTok video search API and like rates

[简体中文](README.zh-CN.md) · [OneFeedAPI](README.md)

Video C has 60 likes from 800 views, a 7.5% rate. B has zero views and no defined rate. Include the denominator in weekly comparisons so that a tiny sample is visible to the reader.

## Try the example and check the result

Run from the repository root.
```sh
python3 report.py
```
First record from the [input fixture](sample.json).
```json
{
  "id": "demo-A",
  "metrics": {
    "views": 1500,
    "likes": 30
  }
}
```
Computed report excerpt
```json
{
  "video": "demo-C",
  "url": null,
  "views": 800,
  "likes": 60,
  "like_rate_pct": 7.5
}
```

## Endpoint reference

- [TikTok video search](https://onefeedapi.com/apis/tiktok/videos/search/?utm_source=github&utm_medium=referral&utm_campaign=tiktok-api&utm_content=reference_en)

Use only public data you are authorized to process. Sample records are fictional. Live calls may incur charges. Review the price and set a budget before requesting another page.

[Sign up for trial credit](https://onefeedapi.com/en/console/?utm_source=github&utm_medium=referral&utm_campaign=tiktok-api&utm_content=guide_en&capability=tiktok.videos.search) · [Pricing](https://onefeedapi.com/pricing/?utm_source=github&utm_medium=referral&utm_campaign=tiktok-api&utm_content=guide_en)
