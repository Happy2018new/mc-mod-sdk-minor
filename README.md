# mc-netease-sdk

Minecraft Netease Edition modAPI 的公开接口存根，复刻自 PyPI 上发布的
[`mc-netease-sdk` 3.9.0.79920](https://pypi.org/project/mc-netease-sdk/)。

该项目用于在游戏引擎外进行代码补全、静态分析和 Mod 开发。绝大多数 API
只有签名、类型注释和文档，函数体为 `pass`；运行时行为由《我的世界》中国版
引擎提供。

部分深层模块依赖游戏引擎注入的全局符号，或包含仅在目标运行时成立的循环导入，
因此不能把“在普通 Python 解释器中导入所有模块”当作运行时兼容性保证。

## 安装

```bash
python -m pip install .
```

## 使用

导入路径与游戏开发环境保持一致，例如：

```python
import mod.client.extraClientApi as clientApi
import mod.server.extraServerApi as serverApi
from mod.common import minecraftEnum
```

## 上游快照

- 版本：`3.9.0.79920`
- 发布日期：`2026-07-20`
- 上游 wheel：`mc_netease_sdk-3.9.0.79920-py2-none-any.whl`
- wheel SHA-256：`5fb07adc834595b2330c1d6d80620b889fd6f304b4f5c1fe06a08cd71e21efcc`
- 上游许可证元数据：`MIT Licence`

仓库中的上游 Python 文件按 wheel 内容原样保留。仓库构建配置、说明文档和
测试是为了让该快照可以独立安装、校验与继续维护。

本仓库的分发配置将 wheel 标记为 `py2.py3-none-any`，因此可以直接安装到
Python 3 环境；上游 294 个 Python 文件没有因此被修改。

## 验证

```bash
python -m unittest discover -s tests -v
python -m pip wheel . --no-deps --no-build-isolation --wheel-dir dist
```
