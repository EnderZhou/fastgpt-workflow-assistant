# FastGPT工作流生成助手

完善对话重置：入口统一判定明确指令，问句和否定保留草稿，在途动作保留执行锁与只读复查。新增状态保存与旧确认回归用例。

当前公开版本：`v3.0.8`（2026-12-30）。

一个面向 FastGPT 及兼容自托管实例的开源 Codex Skill，用于把 AI 应用、Agent 和自动化工作流当作可版本化、可测试、可回滚的软件工程项目来开发。

它会先判断需求属于确定性流程、单模型生成、RAG 问答、工具查询、审批写回、多工具 Agent、事件/批量任务还是混合编排，再选择合适的骨架。它可以根据内置版本化模板生成候选工作流 JSON，辅助修改既有 JSON，按需治理知识库，生成测试用例，执行离线校验、接口回归和导入回读检查，并根据真实导入错误与使用反馈持续迭代。

> 本项目是独立维护的社区工具，与 FastGPT、Sealos 及其关联方不存在隶属、赞助或官方背书关系。“FastGPT”等名称及相关商标归其权利人所有。本仓库不分发 FastGPT 源码或品牌素材。

## 各平台入口

- WorkBuddy 技能 · [FastGPT工作流生成助手](https://www.workbuddy.cn/share/asset?shareCode=LQ5ANgAzVWQyyGmPoj1wiA&sig=ohVd-Mqet-3f4hjQ)
- WorkBuddy 专家 · [FastGPT工作流专家](https://www.workbuddy.cn/share/asset?shareCode=sW4WuSlmFIvYnxZ2fzbKWt&sig=OeppA27NrqSMV4Tk)
- 技能平台 · [SkillHub](https://skillhub.cn/skills/indiv-enderzhou/fastgpt-workflow-assistant) · [ClawHub](https://clawhub.ai/enderzhou/fastgpt-workflow-assistant) · [魔搭 ModelScope](https://www.modelscope.cn/skills/zptxwd/fastgpt-workflow-assistant) · [技能派](https://skillpie.cn/skills?skill=fastgpt-workflow-assistant) · [千问 AI](https://www.qianwenai.com/hub/skills/@user_cg48t/fastgpt-workflow-assistant) · [虾评（试用版）](https://xiaping.coze.com/skill/02b3a3e9-be99-4b91-ae7a-cd4f6b262b00)

## 3.0.8 更新

补齐随包许可和素材说明。以下为沿用的工作流能力。

处理多 Sheet Excel 时，逐表记录读取范围、候选行和来源单元格。跨表去重后，即使设备总数相符，也要核对每张表是否读全。正文与附件范围有分歧时，先说明差异，请用户确定本批范围。

大批量状态查询可以分组。遇到网关 504，保留已经查明的设备，单列失败组和缺失项。业务要求整批预查时，等结果齐全再请求一次确认；聊天里的分页仅影响展示。

WorkBuddy 专家和内置技能均为 3.0.8。分享入口遇到身份校验或 HTTP 401/403 时，记录受阻步骤，继续离线校验。

完整记录见[3.0.8 发行说明](release-notes-v3.0.8.md)。

## 主要能力

- 无需用户先导出“最小工作流”，可从已登记模板生成候选 JSON。
- 仅在明确涉及 FastGPT、其导出 JSON 或相关迁移集成时自动匹配，不介入 n8n、Dify、Coze 等其他平台的独立任务。
- 覆盖 RAG 与非 RAG 场景，包括 API 查询、写操作审批、多工具 Agent、定时/批量/事件驱动和混合编排。
- 区分候选 JSON、离线结构验证、目标实例导入和真实运行回归四种状态。
- 对工作流节点、连线、模型、布局和回读差异进行自动检查。
- 仅在项目确实使用知识库时审计文档结构、重复、长度、链接和可选安全策略。
- 按主要任务模式生成核心、边界、失败、权限、安全、副作用和性能测试用例。
- 通过 FastGPT 分享接口执行低频功能回归，并把首次失败与复测分开记录。
- 使用统一断言内核评估接口执行结果和离线结果，支持 Unicode 规范化、节点、运行异常、长度和时延门禁。
- 校验跨节点变量引用和应用版本标签，拒绝空期望、矛盾断言及单目标查询中的无关标识符扩散。
- 根据脱敏功能画像生成可复现随机用例，并输出不含业务正文的工作流版本差异报告。
- 支持文件/图片输入、多文件解析完整性检查，以及文件内容在判断和 AI 节点之间的显式传递配置。
- 可生成 Trae、WorkBuddy、Hermes 和通用 Agent Skills 客户端的导入包。
- 将原始测试证据与可分享脱敏摘要分级保存，避免在协作材料中暴露业务正文或本地路径。
- 在用户授权且浏览器可用时，辅助完成非生产实例的导入、配置、运行和回读验证。
- 内置语义化版本、版本一致性检查、SHA-256 校验、显式更新与回滚方案。

## 发行与安装核对

专家和内置技能版本均为3.0.8，正式构建标识为`3.0.8-20261230-reset`。本地迭代修订不是独立公开发行。导入后用实际加载目录核对版本清单；需要检查覆盖完整性时执行：

```text
python scripts/verify_expert_install.py release-package.zip /actual/installed/directory --output install-report.json
```

比较只读、不自动修复。公司实例端点、shareId、原始测试日志和本机实例注册表不包含在公开包内；换电脑需迁移自己的受控配置。

## 安装

### 下载最新版

本仓库提供两个固定入口：

- 版本清单：`https://github.com/EnderZhou/fastgpt-workflow-assistant/releases/latest/download/latest.json`
- 最新安装包：`https://github.com/EnderZhou/fastgpt-workflow-assistant/releases/latest/download/fastgpt-workflow-assistant-latest.zip`

每个 Release 同时保留版本化安装包，例如 `fastgpt-workflow-assistant-v3.0.8.zip`，用于审计与回滚。压缩包根目录直接包含 `SKILL.md`，没有多余的外层目录；精简生产包不携带打包脚本、研发期测试夹具和工程调研资料。

### WorkBuddy 开放平台发布

请下载[WorkBuddy专用最新版](https://github.com/EnderZhou/fastgpt-workflow-assistant/releases/latest/download/fastgpt-workflow-assistant-WorkBuddy-latest.zip)，不要上传上面的通用包。专用包根目录直接放SKILL.md，资源目录下只放文件，并补齐中英文展示名、描述、版本及作者；详见[客户端分发说明](skill/fastgpt-workflow-assistant/references/桌面Agent分发.md)。3.0.8已离线验证包结构和元数据，尚待目标开放平台实际上传确认。

公开技能只包含通用工作流设计、调试、测试与发布方法；不内置公司网络准入、设备类型、期限或资产平台策略。

### 从源码安装

将以下目录复制到本地 Skills 目录：

```text
skill/fastgpt-workflow-assistant/
```

安装后可使用类似请求触发：

```text
使用 FastGPT工作流生成助手，根据这份需求选择合适的工作流模式，生成可导入 JSON 和测试用例。
```

```text
检查当前技能版本；如果有更新，只报告可信下载地址和校验信息，不要自动覆盖安装。
```

### Hermes Agent

本仓库的 Hermes 适配见 [Hermes 运行指南](skill/fastgpt-workflow-assistant/references/Hermes适配.md)。支持 Python 标准库离线工具和已授权分享接口回归；不要求桌面浏览器、uv 或 Docker 权限。分发脚本会额外生成带单层技能目录的 `*_Hermes_folder.zip`，安装到当前 Hermes profile 实际使用的 skills 根目录或分类目录。

技能支持专家版本证据盘点、交付JSON静态分支图契约与普通用户实测交付指南，并保留日志驱动优化等既有能力。安装后检查技能发现与包内冒烟测试，平台导入和真实运行须另外验证。

## 多版本 FastGPT

新增 [多版本适配指南](skill/fastgpt-workflow-assistant/references/多版本适配.md)，按官方资料区分旧版能力边界、4.16 与 4.17 的模型/工具差异。模型保留与回读检查同时覆盖旧名称字段和新稳定 ID 字段。文档覆盖、离线检查和目标平台运行验证分别记录，不把旧模板标记当作服务器版本，也不承诺未测试版本已可直接导入。

## 版本检查与更新

本地查看版本：

```powershell
python skill/fastgpt-workflow-assistant/scripts/check_skill_version.py
```

与固定发布清单比较：

```powershell
python skill/fastgpt-workflow-assistant/scripts/check_skill_version.py `
  --manifest https://github.com/EnderZhou/fastgpt-workflow-assistant/releases/latest/download/latest.json
```

脚本只检查版本、技能名和可选安装包哈希，不会静默下载或安装。更新前保留旧版 ZIP 或备份安装目录；更新后重新加载客户端并运行离线自测试。详细步骤见 [版本与更新](skill/fastgpt-workflow-assistant/references/版本与更新.md)。

## 仓库结构

```text
.
├─ latest.json                        # 仓库中的最新版机器可读清单
├─ skill/fastgpt-workflow-assistant/ # 可安装 Skill 源码
├─ dist/                             # 版本化包、固定最新版包和发布清单
├─ .github/                          # Issue、PR 与持续集成配置
├─ RELEASING.md                      # GitHub Release 发布步骤
├─ CONTRIBUTING.md                   # 贡献指南
├─ SECURITY.md                       # 安全问题报告方式
└─ LICENSE                           # Apache-2.0
```

## 本地验证与打包

```powershell
python skill/fastgpt-workflow-assistant/scripts/test_skill.py
python skill/fastgpt-workflow-assistant/scripts/package_skill.py `
  skill/fastgpt-workflow-assistant `
  dist/fastgpt-workflow-assistant-v3.0.8.zip `
  --profile slim-production --enforce-versioned-name
```

完整仓库压缩包：

```powershell
python tools/package_repository.py . ../FastGPT-Workflow-Generator-Assistant_GitHub_v3.0.8.zip --force
```

## 参与完善

- 使用 Issues 报告缺陷、兼容性问题或提出明确需求。
- 使用 Discussions 交流使用方法、工作流设计和较早期的改进想法。
- 提交 Pull Request 前阅读 [CONTRIBUTING.md](CONTRIBUTING.md)，并附上脱敏样例、目标 FastGPT 版本和验证证据。
- 不要上传真实密钥、Cookie、Token、私有地址、生产数据、内部系统名称或未获授权的公司资料。

建议为仓库启用 GitHub Discussions、Private vulnerability reporting、分支保护和必需的 CI 检查。

## 维护者与联系

- 创建人及维护者：EnderZhou
- 使用问题与优化建议：优先通过 GitHub Discussions 公开交流
- 缺陷与功能请求：通过 GitHub Issues 提交
- 非公开安全问题：使用 GitHub 的 Private vulnerability reporting
- 个人主页：[github.com/EnderZhou](https://github.com/EnderZhou)

公开仓库不展示工号、企业微信、手机号或公司内网地址。如需电子邮件，建议使用专门的公开项目邮箱。

## 许可与权利说明

本仓库按 [Apache License 2.0](LICENSE) 发布。贡献者提交的内容按同一许可证授权。

发布前请完成 [PRE_PUBLISH_CHECKLIST.md](PRE_PUBLISH_CHECKLIST.md)，特别是确认劳动合同、公司制度、保密义务、职务成果归属和第三方材料授权。技术脱敏不能替代权利人授权。

安全审查支持：建设安全原则与已开发JSON只读审查。运行`audit_workflow_security.py`生成脱敏静态清单，需人工及服务端补证，不代表安全认证。

## WorkBuddy 专家 v3.0.8

下载 Release 中的 `fastgpt-workflow-expert-v3.0.8_WorkBuddy_expert.zip`，在专家更新入口提交。展示名为「FastGPT工作流专家」，内置完整技能3.0.8。专家与技能使用相同发行号但分别记录版本；这是发行管理对齐，不改变现有业务工作流格式。技能上传仍选 `_WorkBuddy_import-ready.zip`。

源码：`expert/`；构建：`python tools/build_workbuddy_expert.py`（先生成对应技能ZIP）。新包的目标客户端导入与市场审核待验证。本地/GitHub版本不等于WorkBuddy市场生效版本。

## 依赖与权利说明

非官方 FastGPT 工作流助手，参考 https://doc.fastgpt.io 和 https://github.com/labring/FastGPT 的工作流格式。平台代码另受 FastGPT Open Source License 约束，包内不含平台程序。离线校验使用 Python 和 Node.js。 原创部分采用 Apache-2.0。详见 [随包声明](skill/fastgpt-workflow-assistant/NOTICE.txt)。发布前运行 `python verify_rights.py 发行包.zip`，逐一检查技能及专家包。

本版使用新编的折纸问答测试正常回复、异常前缀和未填写的变量。异常时提示补充信息或转人工，避免回显错误内容。
