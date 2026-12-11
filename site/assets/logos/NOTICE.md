# 专题标志

这些标志用来标明专题对应的公司或产品，商标和版权归各自的公司所有。
SVG 文件取自开源图标库 [lobehub/lobe-icons](https://github.com/lobehub/lobe-icons)（MIT 许可）的 `packages/static-svg/icons`，
除了把尺寸写成 24、改标题、去掉 React 用的 id 后缀，没有改动图形和颜色。

| 专题 | 文件 | 来源文件 |
| --- | --- | --- |
| claude | claude.svg | claude-color.svg |
| openai | openai.svg | openai.svg |
| gemini | gemini.svg | gemini-color.svg |
| grok | grok.svg | grok.svg |
| microsoft | microsoft.svg | microsoft-color.svg |
| meta | meta.svg | meta-color.svg |
| nvidia | nvidia.svg | nvidia-color.svg |
| deepseek | deepseek.svg | deepseek-color.svg |
| qwen | qwen.svg | qwen-color.svg |
| mistral | mistral.svg | mistral-color.svg |
| apple | apple.svg | apple.svg |
| amazon | amazon.svg | aws-color.svg |

亚马逊专题用 AWS 标志（专题副标题是“AWS · Nova”）。单色标志（OpenAI、Grok、Apple 的图形，AWS 的文字部分）用 currentColor，跟随页面文字颜色。
新增专题时：从同一个库里选官方标志放进来，并在 `scripts/lib/topics.mjs` 里写上 `logo: true`。
