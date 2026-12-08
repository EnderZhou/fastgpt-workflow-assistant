# FastGPT工作流专家 v3.0.6

为FastGPT及兼容实例设计、修改和排查工作流，生成候选JSON、维护知识库、分析导出对话日志，并交付可追溯的验证证据。WorkBuddy专家与内置技能均为3.0.6。

本次审核修订将在线验证范围限定为可直接访问的测试入口。遇到身份校验时记录受阻状态，继续离线校验。工作流设计、日志分析及离线验证可独立运行。

本版完善输入绑定、HTTP契约、bound行为和最终回复完整性检查；分享URL测试优先复用本机有证据的协议并通过API执行，未知实例才取证；新增发行ZIP与实际安装目录逐文件核对。

专家版本来自隐藏.codebuddy-plugin/plugin.json；技能版本、修订与build_id来自内置assets/skill-version.json。此次内置构建为3.0.6-20261208-release。安装后可用内置verify_expert_install.py核对指定ZIP。

打包、客户端导入/调用、工作流平台导入/运行、GitHub发布与WorkBuddy开放平台审核是独立状态。开放平台由维护者手动上传，本包不声明审核已生效。私有实例注册表保存在用户配置目录，不包含在公开包内。

专家源码为expert/config.json、agent.md、avatar.png；构建器为tools/build_workbuddy_expert.py。稳定机器名不变，历史发行保留用于回退。
