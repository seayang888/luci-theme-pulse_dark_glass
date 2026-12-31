# luci-theme-pulse_dark_glass

> OpenWrt / ImmortalWrt 的 LuCI 换肤主题：**暗夜玻璃 / Dark Glass**。
> 明亮海面照片做全屏底图，内容做成一块块深色磨砂玻璃卡，侧栏激活项是一枚白色胶囊，强调色是薄荷绿 `#3ee2b4`。
>
> 纯前端皮肤，`Architecture: all`，x86 / ARM / MIPS 通用；不依赖任何外部 CDN、不联网加载字体图标。

![dashboard](docs/dashboard.jpg)

## 特性

- **玻璃拟态**：每块内容都是独立玻璃卡（`backdrop-filter: blur() saturate()`），不是整页一层薄雾，背景照片能真实透出来
- **白色胶囊激活态**：侧栏当前页是白底深字胶囊，并高亮所属分组
- **分组标题「组名 - 当前页」**：如「状态 - 概览」「网络 - 路由」，位置信息只出现在侧栏，页面内不再重复大标题
- **统一线性图标集**：46 枚 24×24 SVG（base64 + mask 上色），替换原生 emoji 图标，激活态自动反色
- **控件入板**：裸压背景的说明文字、筛选控件行、页签条、页脚都收进小玻璃板；表格整行宽铺满
- **按钮主次分明**：主操作为实心薄荷绿，次要操作（启动 / 重启 / 停止等）为描边样式
- **表单两列**：宽屏下 `.cbi-value` 自动两列，但带表格 / 小标题 / 文本域的行保持整行宽，避免表格被压成竖排
- **双栏独立滚动**：内容区滚动时侧栏静止不动；菜单比屏幕长时侧栏自己滚，两栏滚动条互不牵连
- **壁纸图库**：服务端随机挑图（登录页同样生效，首屏不闪白），后台「系统 → 主题壁纸」可上传 / 删除 / 固定；图库放在 `/www/luci-static/pulse/bg/`
- **底图可选**：完整版内置海面底图；精简版不含图（46 KB），装完在设置页上传即可，没放图时自动切深青渐变兜底
- **登录页**：整屏海面壁纸打底，左侧一条满高磨砂竖栏放登录卡片（宽 26rem、距左 5%、右侧圆角），与 Cream / Rose 同一版式，配色仍是深青玻璃 + 薄荷（1.1.41）
- **移动端**：窄屏单列、侧栏抽屉化，接口列表不横向溢出
- **状态 → 概览仪表盘（1.1.39）**：把原生四张键值卡改成一屏仪表盘——指标磁贴（CPU 使用率 / 温度·功耗、主频、上游吞吐、内存、连接数）、双列键值表、三栏卡（温度与主动控温 · 转发引擎与硬件卸载 · 核心服务运行矩阵）、内存/存储细分 + 网卡实时速率；数据全部本机直采（`luci.pulse_ov` + LuCI 只读 ubus），有 hwmon / cpufreq / RAPL / ethtool 的机器会自动多出温度、主频、功耗墙与网卡卸载；没有的机器对应磁贴自动隐藏或显示「—」，不报错

## 界面截图

全部截图取自 ImmortalWrt 25.12.2（LuCI 26.249）+ 1680×1050，就是装好包之后的样子。

<table>
<tr>
<td width="50%"><img src="docs/dashboard.jpg" alt="概览"><br><sub><b>状态 → 概览</b>：指标磁贴 + 双列键值表 + 三栏硬件/转发/服务卡，1.1.39 起的新仪表盘</sub></td>
<td width="50%"><img src="docs/realtime.jpg" alt="实时信息"><br><sub><b>状态 → 实时信息</b>：负载曲线用深底图卡，图例数值放在卡内表格里</sub></td>
</tr>
<tr>
<td><img src="docs/firewall-status.jpg" alt="防火墙状态"><br><sub><b>状态 → 防火墙</b>：nftables 流量表，标题板 + 各过滤链说明板 + 规则卡</sub></td>
<td><img src="docs/syslog.jpg" alt="系统日志"><br><sub><b>状态 → 系统日志</b>：页签条深玻璃 + 白胶囊，筛选控件各自入板，日志区独立深底</sub></td>
</tr>
<tr>
<td><img src="docs/routes.jpg" alt="路由"><br><sub><b>状态 → 路由</b>：IPv4/IPv6 页签、IPv4 邻居整表铺满整卡宽</sub></td>
<td><img src="docs/interfaces.jpg" alt="接口"><br><sub><b>网络 → 接口</b>：lan 块信息对齐，主按钮实心、次按钮描边</sub></td>
</tr>
<tr>
<td><img src="docs/dhcp.jpg" alt="DHCP/DNS"><br><sub><b>网络 → DHCP/DNS</b>：设置项两列排布，带表格的区块保持整行宽</sub></td>
<td><img src="docs/startup.jpg" alt="启动项"><br><sub><b>系统 → 启动项</b>：「已启用」实心薄荷，启动/重启/停止统一描边</sub></td>
</tr>
<tr>
<td><img src="docs/crontab.jpg" alt="计划任务"><br><sub><b>系统 → 计划任务</b>：文本框独立成字段（深底 + 等宽字体 + 可下拉拉伸）</sub></td>
<td><img src="docs/filemanager.jpg" alt="文件管理器"><br><sub><b>系统 → 文件管理器</b>：路径行入板、文件表铺满整页宽</sub></td>
</tr>
<tr>
<td colspan="2"><img src="docs/wallpaper.jpg" alt="主题壁纸"><br><sub><b>系统 → 主题壁纸</b>：图库缩略图（固定项带薄荷绿描边）、上传 / 删除 / 随机与固定单选</sub></td>
</tr>
<tr>
<td colspan="2"><img src="docs/login.jpg" alt="登录页"><br><sub><b>登录页</b>：整屏壁纸 + 左侧满高磨砂竖栏放登录卡片（1.1.41 起，与 Cream / Rose 同一版式）</sub></td>
</tr>
</table>

## 安装

OpenWrt 25.x / ImmortalWrt 25.x（apk）：

```sh
apk add --allow-untrusted /tmp/luci-theme-pulse-1.1.45-r1.apk
```

23.05 / 24.10（opkg）：

```sh
opkg install /tmp/luci-theme-pulse_1.1.45-r1_all.ipk
```

### 关于安装包体积：包内含一张底图

主题要一张全屏底图才好看，默认把它打进了包里：

| 包 | 体积 | 说明 |
| --- | --- | --- |
| `luci-theme-pulse-1.1.45-r1.apk` | **约 253 KB** | 含 `bg.webp`（2048×1152，188 KB） |
| `luci-theme-pulse_1.1.45-r1_all.ipk` | **254,740 B** | 同上，opkg 版本 |
| `luci-theme-pulse-1.1.45-r1-nobg.apk` | **约 63 KB** | **不含底图**，装完自己放图 |
| `luci-theme-pulse_1.1.45-r1_all-nobg.ipk` | **约 64 KB** | 同上，opkg 版本 |

也就是说 **253 KB 里有 188 KB 是那张海面照片**，主题本体（CSS / JS / 图标 / 壁纸设置页 / 概览仪表盘）一共 65 KB 左右。
嫌包大、或者想用自己的图，装带 `-nobg` 的精简版：

```sh
apk add --allow-untrusted /tmp/luci-theme-pulse-1.1.45-r1-nobg.apk
```

装完到「系统 → 主题壁纸」上传自己的图就行（见下节），也可以 scp 或直接覆盖
`/www/luci-static/pulse/bg.webp`。没放图也能用：主题检测不到任何底图时会自动切到
深青渐变 + 光斑的兜底背景，玻璃卡照样有层次，不会出现黑屏或白底。

> 注意：完整版和精简版**同名同版本**（都叫 `luci-theme-pulse`），装哪个就覆盖哪个。
> apk 升级只会清理包内清单里的文件，所以从完整版换到精简版时自带的 `bg.webp` 会被删，
> 但你自己传进 `bg/` 图库的图不受影响。

装完到「系统 → 语言和界面 → 设计」选 **Pulse**，或直接：

```sh
uci set luci.main.mediaurlbase='/luci-static/pulse'; uci commit luci
```

> 本包**不带** `provides: luci-theme`，可与系统自带主题共存，随时切回。

## 换壁纸

从 1.1.36 起，壁纸有了**图库**，换图不用再 scp：后台「系统 → 主题壁纸」里可以直接上传。

![主题壁纸设置页](docs/wallpaper.jpg)

- **上传**：jpg / jpeg / png / gif / webp，单张 1 KB – 8 MB。上传前会校验文件名、扩展名、
  大小和文件头（魔数），不合格直接拒收；重名不覆盖，先删再传。
- **随机 / 固定**：默认每次刷新随机挑一张（登录页和后台共用同一套逻辑，图在服务端选好，
  首屏不闪白）；也可以把某一张「设为固定」。
- **图库位置**：`/www/luci-static/pulse/bg/`。放多张就轮播，删到空就自动找回退图。

不装设置页也能用，三条路任选：

| 做法 | 说明 |
| --- | --- |
| 后台「系统 → 主题壁纸」上传 | 推荐，可多张随机 |
| 把图 scp 到 `/www/luci-static/pulse/bg/` | 效果和上传一样，`chmod 644` |
| 覆盖 `/www/luci-static/pulse/bg.webp` | 旧做法，单图，仍然支持 |

优先级：**图库里有图就用图库（随机或固定）** → 图库空则用单张 `bg.webp` → 都没有就切深青渐变 + 光斑兜底。

建议 16:9、明亮通透的照片（晴空 + 海面效果最好），控制在 200~400 KB。背景偏亮时把 `src/pulse.css` 里 `--pl-card` / `--pl-glass` 的不透明度调高一点即可。

## 构建

```sh
python3 tools/build.py      # src/cascade-base.css + src/pulse.css -> htdocs/.../cascade.css，并出 ipk
sudo ./tools/build_apk.sh   # 出 25.x 用的 apk（apk-tools 3 ADB 格式）
python3 tools/genicons.py   # 重新生成图标 CSS 段（改 ICONS 字典后必须跑，写入 src/pulse.css 的 @@ICONS_START@@..@@ICONS_END@@）
```

- `src/cascade-base.css`：取自 openwrt/luci master 的 bootstrap `cascade.css`，不改
- `src/pulse.css`：本主题全部皮肤，改色 / 间距 / 字号只动这里
- `src/pulse.css` 末尾的 `@@ICONS_START@@ … @@ICONS_END@@` 段由 `genicons.py` 生成，不要手改
- `htdocs/luci-static/pulse/pulse-dom.js`：DOM 归一化脚本，把裸块、表格、控件行、说明文字归并成玻璃卡（`MutationObserver` 监听动态渲染）
- `htdocs/luci-static/resources/menu-pulse.js`：侧栏菜单渲染器（由 bootstrap 的 `menu-bootstrap.js` 派生，Apache-2.0），含 emoji → 图标 key 映射
- 模板 `ucode/luci/template/themes/pulse/*.ut`：改写自官方 bootstrap，保留 LuCI 依赖的 DOM id（`#topmenu` / `#indicators` / `#maincontent` / `#tabmenu`）

## 目录结构

```
src/        cascade-base.css + pulse.css（皮肤源文件）
htdocs/     主题静态资源（cascade.css 产物、pulse-dom.js、bg.webp、logo.svg、view/pulse-bg.js）
ucode/      LuCI 模板（header / footer / sysauth）
root/       rpcd 壁纸脚本、ACL、菜单、uci-defaults
tools/      build.py、build_apk.sh、genicons.py
docs/       README 用截图
```

壁纸这一套的文件：

| 文件 | 作用 |
| --- | --- |
| `ucode/luci/template/themes/pulse/header.ut` | 服务端挑图，输出 `--pulse-bg` 变量 / `.pulse-no-bg` |
| `htdocs/luci-static/resources/view/pulse-bg.js` | 「系统 → 主题壁纸」设置页 |
| `root/usr/libexec/rpcd/luci.pulse_bg` | 图库列表、上传落盘、删除 |
| `root/usr/share/rpcd/acl.d/luci-theme-pulse.json` | 只放行这个页面的 ubus/uci/临时文件 |
| `root/usr/share/luci/menu.d/luci-theme-pulse.json` | 菜单项注册 |

## 版本

| 版本 | 变更 |
| --- | --- |
| 1.0.x | 暗夜玻璃雏形：磨砂卡片、白色胶囊侧栏、玻璃登录页；底图从纯 CSS 渐变演进到高清海浪照片 |
| 1.1.0 | 覆盖 LuCI 的 `--text-color-*` / `--background-color-*` 变量，解决新版 cascade 下标题、表格文字发黑 |
| 1.1.15–1.1.25 | 侧栏分组标题「组名 - 当前页」、表格行垂直居中、卡内表格铺满、下拉框完整显示 |
| 1.1.26 | 裸压背景的控件行 / 说明文字收进小玻璃板；文件管理器白条修成深玻璃；补 `net` 图标 |
| 1.1.27–1.1.28 | 侧栏 emoji 全部替换为统一线性图标集（46 枚） |
| 1.1.29 | 文件管理器表格 `width:400px` 写死修掉，表格铺满；DHCP 页两列布局不再压坏表格 |
| 1.1.30 | 启动项按钮主次分层（实心 / 描边）；页脚成玻璃胶囊；计划任务文本域独立成字段 |
| 1.1.31 | 页面顶部页签条（系统日志 / 文件管理器）统一成深玻璃条 + 白胶囊 |
| 1.1.32 | 侧栏字号整体 +0.5px（分组 14.5 / 一级 14 / 二级 13.5），长菜单名不截断 |
| 1.1.33 | 修「保存并应用」下拉按钮：深底/薄荷字只留在展开列表里，收起时文字不再被裁、箭头不再压字；计划任务空文本域限高（42vh）+ 可手动拉伸 |
| 1.1.45 | **目录树展开记忆**：点开的分组状态记到 localStorage，点里面任意子页面刷新跳转后仍保持展开，只有再点一次根目录标题才收起；默认仍是全部折叠 |
| 1.1.44 | **左侧目录树改造**：根目录（分组标题）文字改为偏暗的钢青色，展开后的子目录项是近白色，父级与子项一眼可分；默认全部折叠，点分组标题才展开（当前页仍以「状态 - 概览」这类后缀写在标题上）；菜单脚本 menu-pulse.js 改用主题版本号做缓存参数，升级后不再吃到浏览器里的旧菜单 JS |
| 1.1.43 | **修「刚登录时的概览还是旧版式，点一下菜单再回来才变新仪表盘」**：登录后第一屏落在 `/cgi-bin/luci/`（LuCI 根路径默认就是概览），而 `ov-dash.js` 之前只认 `/status/overview` 路径，直接提前退出；现在两种路径都识别，登录后首屏即渲染新仪表盘 |
| 1.1.42 | **登录页竖栏更透**：左侧磨砂竖栏底色不透明度从 .42/.58 降到 .16/.30，天空和海面能更明显地透出来，卡片与文字对比度不变 |
| 1.1.41 | **登录页换版式**：和 cream / rose 同一套布局——整屏海面壁纸打底，左边一条满高磨砂竖栏（宽 26rem、距左 5%、右侧圆角）放登录卡片，窄屏竖栏铺满整屏；配色仍是深青玻璃 + 薄荷，卡片、输入框、按钮样式不变 |
| 1.1.40 | 修「升到 1.1.39 后浏览器里还是旧概览」：模板引用的 `cascade.css` / `pulse-dom.js` / `ov-dash.js` 之前没有版本参数，浏览器按启发式缓存继续用旧的 CSS 或早先的 404 结果，页面上看起来就跟没升级一样；现在都带上 `?v=1.1.40`，升级后刷新即生效 |
| 1.1.39 | **状态 → 概览仪表盘**：原生「系统 / 内存 / 存储 / 网络」四张卡换成自建 `#ov-dash`（磁贴 + 双列键值表 + 三栏硬件/转发/服务卡 + 内存·存储·接口细分），每 5s 自行取数重绘（首轮 1.2s 补采一次让速率立刻出来）；取数走新增只读 rpcd 脚本 `luci.pulse_ov`（CPU 主频/调频/指令集、hwmon+thermal、RAPL、conntrack、各网卡计数、上游网卡驱动/卸载/RSS、fw4/Flow Offloading/Packet Steering、已启用服务运行状态），其余用 `luci` / `luci-rpc` / `network.interface` 现成只读接口，模板已同步补 ACL；隐藏旧卡用 `.ov-hide` 类（不能改内联样式，原生 5s 重绘会清掉）；自建卡片带可记忆的「隐藏 / 显示」按钮；无传感器的 QEMU/armsr 上自动退化为 CPU 使用率磁贴与「—」占位，x86 软路由上会多出温度·功耗、主频、RAPL 与网卡卸载几行 |
| 1.1.38 | 图库为空时不再画表格：原先 `td colspan=4` 的提示行在「表格整行宽铺满」布局下失效，路径文字会挤进「预览」列、表头错位，现改为直接一段说明；缩略图尺寸内联兜底，pulse / cream 同时安装时在另一套皮肤里也能正常显示；菜单项改名为「壁纸 · Pulse」，和 cream 的「壁纸 · Cream」区分，不再两个同名「主题壁纸」 |
| 1.1.37 | 安装/升级后自动 `/etc/init.d/rpcd reload`：1.1.36 装完 `ubus call luci.pulse_bg` 要手动重启 rpcd 才注册得上，「主题壁纸」页在刚装好时会显示空列表；其余与 1.1.36 相同 |
| 1.1.36 | 壁纸图库：服务端随机挑图（`--pulse-bg` 变量，登录页与后台共用、首屏不闪白），新增「系统 → 主题壁纸」上传/删除/固定设置页，上传走 rpcd 校验落盘；图库 `/www/luci-static/pulse/bg/`，兼容旧的单图 `bg.webp`；去掉抢 `luci-theme` 虚拟包名的 `Provides` |
| 1.1.35 | 底图可选：新增不含预置底图的精简版安装包（40 KB，完整版 225 KB）；没有 `bg.webp` 时自动切深青渐变 + 光斑兜底背景，玻璃卡不塌 |
| 1.1.34 | 左右两栏各自独立滚动：内容区滚动时侧栏纹丝不动，菜单过长时侧栏自己滚，宽屏下整页不再整体滚动（≤854px 抽屉模式保持原样） |

## 许可

Apache-2.0（沿用 openwrt/luci 的 bootstrap 资源许可）。
