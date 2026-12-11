# 项目最终报告 —— MyLRMP GUI 改版（slug `mylrmp`）

- 项目：MyLRMP —— 公司、代理与官员三类门户的仪表板与侧边栏 GUI 改版
- Slug：`mylrmp` · 项目目录：`projects/mylrmp/`
- 作者：[Leader] · 节点 `workforce-win11` · 发布日期 2026-12-08 (+08)
- 交付仓库：`developer-unijaya/mylrmp2` · 工作树 `C:/Users/Admin/work/mylrmp2`
- 基础分支：`irfan_dev`（`64c153fa`）· 任务分支：`TC-001-003/gui-revamp`
- 状态：**已交付，并作为草稿 PR 推送；CR 已批准；QA 在三个环境门禁上有条件签核；项目尚未
  关闭 —— 本报告的翻译正在进行中。**
- 本报告的英文源文件为冻结版本，三份译文均自该源产出；源文件在发布后不再编辑。

---

## 1. 范围

本次工作覆盖三个门户视图，改版内容包括布局、视觉层级、导航（侧边栏顺序、分组、标签）、
KPI 呈现方式与移动端行为。任何内部内容页面、后端逻辑、身份验证、数据模型或 i18n 文案都不
在范围内。

| # | 门户 | 路由 | 布局文件 | 页面文件 |
|---|---|---|---|---|
| 1 | 公司 | `/industri` | `resources/js/Layouts/IndustriLayout.vue` | `resources/js/Pages/Industri/Dashboard.vue` |
| 2 | 代理 | `/industri/pilih-syarikat` | `resources/js/Layouts/IndustriLayout.vue` | `resources/js/Pages/Industri/PilihSyarikat.vue` |
| 3 | 官员 | `/pegawai` | `resources/js/Layouts/OfficerLayout.vue` | `resources/js/Pages/Officer/Dashboard.vue` |

**范围内：** 上述三个实际运行的 Inertia/Vue 布局与页面、共享的 `resources/css/app.css`
改版横幅（`app.css:8458–8505`），以及 `config/mylrmp-modules.php` 中的导航模型。

**不在范围内：** `resources/views/**` 下的所有文件（只读的内容契约）、`app/`、
`routes/`、`database/`、身份验证、中间件、`resources/js/sidebarPortal.ts`、新增的颜色或
设计令牌、i18n 文案，以及任何生产部署或合并操作。

---

## 2. 已交付的变更集 —— 7 个文件

相对于 `origin/irfan_dev`（`64c153fa`）的差异：**7 条路径，188 行新增，36 行删除，
0 个新增文件，0 条 `resources/views/` 下的路径**。

| # | 文件 | 行数 | SHA-256 前缀 | 意图 |
|---|---|---|---|---|
| 1 | `config/mylrmp-modules.php` | 583 | `d2bdf0cf` | TC-001 `industri_nav` 仅重排 —— 0 项丢失、0 项重复、0 个 URL 变更 |
| 2 | `resources/css/app.css` | 8505 | `567a07dc` | TC-003 `.rvp-*` 横幅，TC-004 B2/M5，Q3 修订案 3.2 与 B1 |
| 3 | `resources/js/Layouts/IndustriLayout.vue` | 757 | `43a65e8e` | TC-001 限定作用域的 KPI CSS，TC-004 M1，Q3 修订案 3.1 |
| 4 | `resources/js/Layouts/OfficerLayout.vue` | 266 | `e7ca0ae1` | TC-003 `rvp-nav`，TC-004 `rvp-topbar`，Q3 `rvp-sidebar` |
| 5 | `resources/js/Pages/Industri/Dashboard.vue` | 253 | `77f8d6b0` | TC-001 主 KPI、操作 chip、页脚链接 |
| 6 | `resources/js/Pages/Industri/PilihSyarikat.vue` | 79 | `62ad6ee2` | TC-002 选择器，TC-004 N1/N2 |
| 7 | `resources/js/Pages/Officer/Dashboard.vue` | 270 | `fdfb24a5` | TC-003 磁贴，TC-004 M2 |

各文件新增行数：46 / 49 / 59 / 6 / 19 / 33 / 12。`app.css` 是单个仅含新增的 hunk
（`@@ -8454,3 +8454,52 @@`，49 行新增，0 行删除）；基线手机端代码块
`app.css:7828-7834` 与基础分支逐字节相同。可逆性：删除 `.rvp-*` 横幅并移除七个
`rvp-*` class 属性即可恢复此前的渲染结果。

### 2.1 各视图获得的内容

- **公司门户 `/industri`** —— 侧边栏重新分组并重排为
  `RACUN → e-Premis → e-HTP → e-PCO → e-Iklan → e-Exam → e-Lesen LRMP → i-Services → e-Import → BAJA`，
  Akaun 分组为 `Profil → Ejen → Bayaran → Temujanji → Pratonton SRS (external) → Aplikasi Mudah Alih (external)`。
  外部叶子节点改用 `sr-only` 的新标签页提示，而非信息过载的 `:title`。四张 KPI 卡片，其中一张为主卡（`Dalam Proses`，3 px 强调边框，以及仅在计数非零时
  显示的 `PERLU TINDAKAN` chip），页脚链接指向 `/industri/permohonan`。
- **代理门户 `/industri/pilih-syarikat`** —— 每个公司行一个按钮，共三种文案
  （`Teruskan dengan syarikat ini`、`Bertindak bagi syarikat ini`、`Sedang bertukar…`），
  spinner 仅出现在被点击的行上，POST 期间所有行按钮均被禁用，通过每行 3 px 透明左边框实现
  行对齐，遵守 reduced-motion 设置，空状态不会陷入死胡同。
- **官员门户 `/pegawai`** —— 模块磁贴采用 `.rvp-*` 命名空间的磁贴处理，统一的内边距以及
  28 px/16 px 的数值层级；每个 e-Lesen 磁贴仅有一个跳转控件，由子项数量决定
  （1 个 → 直接跳转到该子项；2 个及以上 → 仅显示子项按钮，没有 `Buka` 页脚；0 个 → 不显示
  控件），被弱化的统计磁贴恢复为基线 `opacity: 0.35` 行为。
- **两个门户在 ≤480 px 时** —— 11 个 industri 与 12 个 officer 顶部栏控件，以及每个门户
  5 个侧边栏控件，均达到 44×44 px 下限；另加一条空间预算规则，移除搜索容器的右外边距。

---

## 3. 决策与裁定

所有裁定均记录在 `projects/mylrmp/00-brief/` 下，并对本项目各角色具有约束力。

| ID | 决策 | 影响 |
|---|---|---|
| **D1** | 改版针对指定的 Blade 布局与视图文件；[Spec] 必须在定稿前核验实际渲染路径。 | 随简报发布；在实际路径被测定后由 D2 取代。 |
| **D2** | 范围 = 仅限实际运行的 Inertia/Vue 路径。维持对 PR #7 评审中 B1 的认定；5 个 Blade 文件恢复为基线，删除 1 个孤立 Blade 文件；不扩大范围。 | 将变更集从 13 条路径（其中 6 条为 Blade）缩减为 7 个实际路径文件。理由：`00-brief/ruling-pr7-scope-b1-b3.md`。 |
| **D3** | Q3 设计修订案整体具有约束力；修复轮从两条顶部栏规则扩大到修订案 §3.1 与 §3.2 的全部内容，外加 B1、N1 与 N3。AC6 未被缩小。 | 取代 TC-004 第 2 项仅限于顶部栏的解读。任务卡 `00-brief/TC-005-q3-amendment-closeout.md`；理由 `00-brief/ruling-pr7-r3-m1-amendment-scope.md`。 |

### 3.1 阻塞性问题及其处理

| ID | 问题 | 处理 |
|---|---|---|
| **B1** | 超出范围的 Blade 重写：变更集中包含 6 条 `resources/views/**` 路径，其中包括一个新添加的孤立视图。 | 维持。5 个被修改的 Blade 文件全部恢复为 `origin/irfan_dev`（blob 完全一致：`b11b8318`、`cf6133bc`、`c54a2bf1`、`42f0b39c`、`9524afa6`），并删除 `resources/views/industri/pilih-syarikat.blade.php`。现存 0 条 Blade 路径。 |
| **B2** | TC-003 AC8 命名空间违规：`.module-grid` 与一条顶部栏规则在改版横幅内被写成全局选择器。 | 已修复。删除 `.module-grid`，将顶部栏规则重新锚定到 `.rvp-topbar`，并移除 `.prof-btn`（一个 `aria-hidden` 的头像 span，不是控件）。横幅内每个选择器现在都带有 `.rvp-` 前缀。 |
| **B3** | 补丁无法应用到当前工作树；应用证据将 "exit 0" 呈现为干净应用，而工作树实际上已是后像（post-image）。 | 作为证据问题而非代码问题修复。`03-dev/checks/patch-apply.txt` 现在是一份带标签的双状态记录（在干净基线上正向应用 exit 0；在工作树上正向应用 exit 1；在工作树上反向应用 exit 0），`changeset.md` 明确说明了工作树与补丁之间的关系。 |

### 3.2 主要问题与次要问题

| ID | 问题 | 处理 |
|---|---|---|
| **M1** | rail 模式下侧边栏项的 `:title` 用新标签页提示替换了模块名称。 | 已修复：保留 `rel ? item.label : …`；提示移至 `sr-only` span。 |
| **M2** | 每个 e-Lesen 磁贴有两个跳转控件（一个 `Buka` 页脚加子项链接）。 | 已修复：在全部三种子项数量情形下，每个磁贴恰好一个控件。 |
| **M3** | 官员顶部栏的 44 px 规则未锚定在 `.rvp-topbar` 上。 | 已修复：`<header class="topbar rvp-topbar">`。 |
| **M4** | 该编号下未提出缺陷；评审序列为 M1、M2、M3、M5。 | 无需关闭。在此列出，以免编号空缺被误读为遗漏项。 |
| **M5** | 改版横幅强制 `.rvp-tile .tile-stat.muted { display: none }`，隐藏了被弱化的统计项。 | 已回退；恢复基线 `app.css:1344` 的 `opacity: 0.35` 行为，该选择器在任何位置都不再出现 `display: none`。 |
| **N1** | 代理选择器的当前行强调效果破坏了行对齐；两个门户之间的搜索控件不对称。 | 已修复：所有行使用 3 px 透明边框；`.topbar-cari`、`.hdr-cari` 与 `.status-talian` 现在对称出现在两个顶部栏列表中。 |
| **N2** | spinner 忽略 reduced-motion；变更集中的一处 specificity 数值有误。 | 已修复：在 `prefers-reduced-motion` 下设置 `animation: none`；specificity 记录为基线 `(0,5,0)`、industri 规则 `(0,4,0)`、`.rvp-topbar` `(0,3,0)`。 |
| **N3** | `static-check.mjs` 只断言手工挑选的子集，因而无法发现缺失的选择器。 | 已修复：该检查现在独立构建预期集合，并按门户断言完整枚举，且记录了负向对照（negative control）。 |

### 3.3 Q3 修订案 —— 关闭最后一个缺陷的约束性文本

该修订案（`02-design/TC-001-003-amendment-q3.md`）要求在 `max-width: 480px` 下：

- 对 `.brand-anchor`、`.nav-a`、`.nav-parent`、`.nav-child`、`.sidebar-togol` 设置侧边栏
  下限，`min-width` 与 `min-height` 均为 44 px `!important`，两个门户均适用；
- 对完整枚举设置顶部栏下限 —— industri 门户 11 个控件、officer 门户 12 个控件，包含
  `.hdr-cari`（B1）、`.topbar-cari` 与 `.status-talian`（N1）；
- 在官员外层 `<nav>` 上使用 `.rvp-sidebar`，同时在 `.sidebar-body` 上保留 `rvp-nav`；
- 在两个门户中通过 `.topbar-cari { margin-right: 0 }` 设置 390 px 空间预算，不使用
  `!important`（它凭 specificity 胜出）；
- `!important` 仅用于 `min-width`/`min-height` —— 四条规则共 8 条声明，未强制任何颜色、
  字体、内边距、display 或布局属性。

已交付的覆盖范围经 [CR] 与 [QA] 各自独立核验：

| 区块 | 选择器数 | 缺失 / 多余 / 重复 | 两个 `min-*` 均为 44 px `!important` | 位置 |
|---|---|---|---|---|
| industri 侧边栏 | 5 | 无 | 是 | `IndustriLayout.vue:738-743` |
| industri 顶部栏 | 11 | 无 | 是 | `IndustriLayout.vue:745-753` |
| officer 侧边栏 | 5 | 无 | 是 | `app.css:8490-8495` |
| officer 顶部栏 | 12 | 无 | 是 | `app.css:8500` |

---

## 4. 评审与 QA 结论

### 4.1 代码评审 —— [CR]，第 4 轮，2026-12-08 14:10

**结论：APPROVE（批准）。** B1、M1、M2、N1 与 N3 全部关闭；0 个阻塞性问题，1 个已记录的
次要问题，2 条说明。[CR] 使用独立解析器从修订案重新推导每一组选择器，而不是阅读开发者的
检查结果 —— 四个区块完全吻合（5/11/5/12），没有缺失、多余或重复的选择器。产物与
`git diff origin/irfan_dev` 逐字节一致（sha256 `3c2c1096…`，27735 B，md5
`a4d426a6c97d2656416e98449995f2d3`），两个补丁文件彼此相同且与实时差异相同，反向应用
exit 0。`!important` 使用纪律成立。报告：`04-cr/pr-7-review-r4.md`。

### 4.2 质量保证 —— [QA]，修订版 2，2026-12-08

**结论：CONDITIONAL PASS（有条件通过）。** 24 项验收标准中：**17 项基于静态证据
PASS (static)，7 项 CONDITION，0 项 OPEN。** 阻塞修订版 1 的两个缺陷均已关闭：D1
（480 px 点按目标）在 TC-001 AC6 与 TC-003 AC6 上现为 PASS (static)；D2（补丁溯源）
已关闭，补丁逐字节相同且反向应用 exit 0。

| 任务 | 验收标准 | PASS (static) | CONDITION | OPEN |
|---|---|---|---|---|
| TC-001 公司门户 `/industri` | 8 | 4 | 4（AC2、AC3、AC4、AC5） | 0 |
| TC-002 代理门户 `/industri/pilih-syarikat` | 7 | 5 | 2（AC3、AC5） | 0 |
| TC-003 官员门户 `/pegawai` | 9 | 8 | 1（AC3） | 0 |
| **合计** | **24** | **17** | **7** | **0** |

七条 CONDITION 行均为按路由的渲染检查 —— 活动导航状态、KPI 值等于其 prop、面板内容未丢失、
抽屉行为、公司行 POST/重定向状态机 —— 这些是静态检查无法产出的。它们属于环境门禁，而不是
代码缺陷。报告：`05-qa/TC-001-004-report.md`。

### 4.3 残留门禁（已列明，未豁免）

| # | 门禁 | 仍开放的原因 | 失败时的后果 |
|---|---|---|---|
| **C1** | `php -l config/mylrmp-modules.php`、`php artisan view:cache`、`php artisan test` | 交付节点上没有 PHP 二进制，也没有 `vendor/` | TC-001 AC7、TC-002 AC6、TC-003 AC7 无法签核为通过 |
| **C2** | `npm ci` 与 `npm run build`（可选 `npx vue-tsc --noEmit`） | 交付节点上没有 `node_modules/` | 模板或类型回归只会在 CI 中暴露 |
| **C5** | 在两个门户上以 390 px 与 480 px 于浏览器中执行渲染审计 | QA 职责为纯静态；本节点不启动服务器 | AC6 自身的 DOM 审计条款与 7 条 CONDITION 行仍未被证明 |

---

## 5. 推送状态

| 项目 | 值 |
|---|---|
| 仓库 | `developer-unijaya/mylrmp2`（fork） |
| 基础分支 | `irfan_dev`，位于 `64c153fa` |
| 任务分支 | `TC-001-003/gui-revamp`，位于 `3a40ec1a`（已推送，远程引用已核验） |
| 拉取请求 | [#796](https://github.com/developer-unijaya/mylrmp2/pull/796) —— **OPEN，草稿**，目标 `irfan_dev`，7 个变更文件，+188 / −36 |
| 提交 | `d553b56c` feat(ui): company and officer dashboard revamp (TC-001..TC-003) → `4fd2bec8` fix(ui): TC-004 — Blade paths out of scope, `.rvp-*` namespace fixes, KPI/tile polish → `3a40ec1a` fix(ui): complete Q3 44px tap-target floor — topbar and sidebar, ≤480 px |
| 预检 | `scripts/gh-doctor.ps1 -Project mylrmp` 在两次推送前均 PASSED 13/13 |
| 推送方式 | `scripts/gh-ship.ps1` —— 先推送，再用范围、CR 与 QA 状态更新 PR 正文 |
| 历史安全 | 无 amend、无 rebase、无 force-push、无合并。合并是人工操作。 |

提交轨迹：`07-git/2026-12-08-branch-merge-tag.log`。

---

## 6. 风险与已记录的副作用

| # | 项目 | 状态 |
|---|---|---|
| R1 | 原始简报中 Blade 与 Inertia 的歧义 | 由 D2 **关闭** —— 已测定实际路径，范围缩减至 7 个文件。 |
| R2 | 简报中未确认代理选择器的视图 | **关闭** —— `resources/js/Pages/Industri/PilihSyarikat.vue`。 |
| R3 | 官员布局体量大；变更必须保持增量式 | **保持** —— 一个增量 class 加一个命名空间横幅；回退即删除。 |
| M3 | industri 侧边栏页脚切换在 ≤480 px 下渲染为 44 px 而非 48 px（−4 px，仅 industri） | 针对 AC6 **接受**（44 ≥ 44）。这是约束性修订案文本的结果，而非开发者错误。设计意图将在 C5 渲染检查中确认；一行修复方案为 `.industri-shell .sidebar-kaki .sidebar-togol { min-height: 48px !important }`。 |
| — | 侧边栏 rail 行从 40×40 增大到 44×44 | 修订案 §2 第 12 行**有意为之**；在 64 px 宽的 rail 内仍留有 10 px 的居中余量。记录在此，以免被误读为回归。 |
| — | 修订案 §5 依据 16 px 搜索外边距做预算，而该外边距在 ≤480 px 下并不适用（适用规则是 `margin: 0 4px 0 auto`），因此实际节省为 4 px，而非 16 px | **已记录** —— industri 顶部栏最终约为 386 px，而修订案表格承诺的本来就是该数值。渲染后的 `scrollWidth <= innerWidth` 测量仍是权威门禁。 |
| N-b | `03-dev/README.md:12-18` 仍引用被取代轮次的 md5 与统计数据；准确记录是其 TC-005 小节与 `changeset.md` | **文档残留**，不影响已交付字节。这些行不得在 PR 正文中引用。 |
| — | 未执行部署，`06-devops/` 中无记录 | **开放** —— 在 C1、C2 与 C5 通过后，合并、部署与部署后冒烟仍由人工负责人承担。 |

---

## 7. CI 或浏览器主机仍须执行的事项

1. **C1，PHP 主机：** `composer install --no-interaction --prefer-dist`；
   `php -l config/mylrmp-modules.php`；`php artisan view:cache`；`php artisan test`
   （至少包含 industrial 与 pegawai 功能测试套件）。预期：0 个语法错误，Blade 可编译，
   测试套件通过。
2. **C2，Node 主机：** `npm ci`；`npm run build`；如已接入则 `npx vue-tsc --noEmit`。预期：
   三项均 exit 0。
3. **C5，浏览器主机：** 启动应用，分别以公司身份与官员身份登录，并在 1440、960、768、
   480 与 390 px 下打开 `/industri`、`/industri/pilih-syarikat` 与 `/pegawai`。
   在 **480 px 与 390 px** 下，对全部 16 个选择器逐字运行修订案 §6 的控制台代码片段，
   并断言**小于 44×44 px 的元素为 0 个**，且两个门户均满足
   `document.documentElement.scrollWidth <= window.innerWidth`。在同批运行中核验：
   每条路由的活动导航项（TC-001 AC2、TC-003 AC3）、KPI 值等于其 prop（AC3）、未丢失任何
   面板或内容（AC4）、抽屉打开与关闭（AC5）、点击公司行 → 所有行按钮禁用、spinner 仅出现
   在被点击行、POST 到 `/industri/pilih-syarikat`、重定向与 flash 消息（TC-002 AC3/AC5）。
   每项标准与每个宽度各截一张 PNG，并将控制台文本一并存入 `05-qa/evidence/`。在 480 px 下
   测量 `.sidebar-kaki .sidebar-togol` 以确认 M3 结果，并向 Design 确认 48 px 页脚行是否为
   预期设计。
4. **全部通过之后：** 人工负责人评审并将 PR #796 合并到 `irfan_dev`，随后部署并在
   `/industri`、`/industri/pilih-syarikat` 与 `/pegawai` 上执行部署后冒烟检查。

---

## 8. 关闭状态

交付已推送、已评审并有条件签核，剩余三项门禁是本节点无法执行的环境门禁。本报告的翻译依据
任务卡 `00-brief/TC-006-final-report-translations.md` 委托，一份简报、三位负责人：

| 角色 | 目标文件 |
|---|---|
| [Trans-MS] | `08-trans-ms/final-report.ms.md` |
| [Trans-EN] | `09-trans-en/final-report.en.md` |
| [Trans-ZH] | `10-trans-zh/final-report.zh.md` |

项目**尚未关闭**（not closed）。只有在三份文件均已存在于磁盘、内容完整，并经核验在结构、
表格、标题、数值、日期与链接上与本源相互一致之后，才会发布项目关闭状态。

---

## 9. 产物索引

| 产物 | 路径 |
|---|---|
| 项目简报与决策记录 | `00-brief/mylrmp-gui-revamp.md` |
| 范围裁定（D2、B1-B3、M1-M5） | `00-brief/ruling-pr7-scope-b1-b3.md` |
| 修订案范围裁定（D3） | `00-brief/ruling-pr7-r3-m1-amendment-scope.md` |
| 任务卡 | `00-brief/TC-001-company-dashboard.md`、`TC-002-agent-industry-listing.md`、`TC-003-officer-dashboard.md`、`TC-004-pr7-fix-round.md`、`TC-005-q3-amendment-closeout.md`、`TC-006-final-report-translations.md` |
| 规格与验收标准 | `01-spec/TC-00{1,2,3}-{spec,acceptance}.md` |
| 设计说明与约束性修订案 | `02-design/README.md`、`02-design/TC-001-003-amendment-q3.md` |
| 变更集与证据 | `03-dev/changeset.md`、`03-dev/PR-07-dev.md`、`03-dev/checks/` |
| 代码评审轮次 | `04-cr/pr-7-review.md`、`-r2.md`、`-r3.md`、`-r4.md` |
| QA 报告与证据 | `05-qa/TC-001-004-report.md`、`05-qa/evidence/` |
| 推送日志 | `07-git/2026-12-08-branch-merge-tag.log` |
| 本报告的冻结英文源 | `00-brief/final-report.en.md` |
