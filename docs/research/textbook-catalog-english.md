# 上海五四制英语教材目录核实（六至九年级）

> 核实日期：2026-12-21
> 用途：为英语学科建 `catalog.json` 与知识点内容包提供教材骨架依据。

## 一、年级范围

上海实行五四制：小学五年、初中四年（六、七、八、九年级）。英语自六年级（初中预备年级）起为独立学科，贯穿六至九年级，共 8 个学期（6A/6B/7A/7B/8A/8B/9A/9B）。教材为上海教育出版社《英语》（牛津上海版，五四制）。

结论：**英语建 g6–g9 全部八个学期**，与数学一致，不同于自八年级起分科的物理、化学。

## 二、目录来源（多来源交叉核实）

| 来源 | 覆盖 | 核实到的关键信息 |
|---|---|---|
| 师梦圆 · 初中英语牛津上海课标版目录 | 6A/6B/7A/7B/8A | 各册 Module→Unit 完整目录 |
| 易文网 · 牛津英语（上海版）教学参考 7B | 7B | Module 1–4 目录（旧结构，供对照） |
| 教习网 · 沪教牛津版（五四制）8B 目录 | 8B | Module 1 Nature and environment / Module 2 Mass media / Module 3 Leisure time |
| 教师之家 · 牛津上海课标版八年级下册 | 8B | 与教习网一致，交叉确认 |
| 百度百科 · 怎样学好牛津英语 8A / 9B / 家默本 9A | 8A/9A/9B | 8A、9A、9B 的 Module→Unit 目录 |

说明：7B 存在新旧两种编排。本目录采用师梦圆现行修订版（Module 1 Garden City and its neighbours / Module 2 Better future / Module 3 The natural elements），与现行教材一致；易文网的 Food and drinks 结构为旧版，仅作对照不采用。

## 三、版本口径说明

- 数学、物理、化学目录统一采用 `sh-jh-2024-54` 版本代号。英语沿用同一版本代号以保持工程结构一致，但教材正文以**牛津上海版（五四制）现行修订版**为准。
- 上海英语新教材（2024 版）自 2024 秋起按年级逐年铺开，截至核实日仅六年级上册有完整公开目录（Unit 1 School life、Unit 2 Family ties、Unit 3 Food、Unit 4 Sports、Unit 5 Animals and us、Unit 6 Travelling around China，采用 Viewing/Listening→Speaking→Reading→Writing→Project 的板块式结构）。为保证六至九年级目录口径统一、可交叉核实，本目录采用现行修订版的 Module→Unit 结构，并在 `version_diff` 中记录新旧差异。

## 四、逐册目录（Module → Unit）

### 6A 六年级第一学期
- Module 1 Family and friends：Unit 1 Family and relatives；Unit 2 I have a good friend；Unit 3 Spending a day out together
- Module 2 Places and activities：Unit 4 What would you like to be?；Unit 5 Open Day；Unit 6 Going to school；Unit 7 Rules round us
- Module 3 Food and drink：Unit 8 The food we eat；Unit 9 Picnics are fun；Unit 10 Healthy eating；Unit 11 Let's make a pizza

### 6B 六年级第二学期
- Module 1 City life：Unit 1 Great cities in Asia；Unit 2 At the airport；Unit 3 Dragon Boat Festival；Unit 4 Staying healthy
- Module 2 Changes：Unit 5 What will I be like?；Unit 6 Seasonal changes；Unit 7 Travelling in Garden City
- Module 3 The natural world：Unit 8 Windy weather；Unit 9 Sea water and rain water；Unit 10 Forests and land；Unit 11 Controlling fire

### 7A 七年级第一学期
- Module 1 Relationships：Unit 1 Relatives in Beijing；Unit 2 Our animal friends；Unit 3 Friends from other countries
- Module 2 My neighbourhood：Unit 4 Jobs people do；Unit 5 Choosing a new flat；Unit 6 Different places；Unit 7 Signs around us
- Module 3 Diet and health：Unit 8 Growing healthy, growing strong；Unit 9 International Food Festival；Unit 10 A birthday party；Unit 11 My food project

### 7B 七年级第二学期（现行修订版）
- Module 1 Garden City and its neighbours：Unit 1 Writing a travel guide；Unit 2 Going to see a film；Unit 3 A visit to Garden City；Unit 4 Let's go shopping
- Module 2 Better future：Unit 5 What can we learn from others?；Unit 6 Hard work for a better life；Unit 7 In the future；Unit 8 A more enjoyable school life
- Module 3 The natural elements：Unit 9 The wind is blowing；Unit 10 Water Festival；Unit 11 Electricity

### 8A 八年级第一学期
- Module 1 My life：Unit 1 Penfriends；Unit 2 Work and play；Unit 3 Trouble!
- Module 2 Amazing things：Unit 4 Numbers；Unit 5 Encyclopaedias
- Module 3 Science fiction：Unit 6 Nobody wins (I)；Unit 7 Nobody wins (II)

### 8B 八年级第二学期
- Module 1 Nature and environment：Unit 1 Trees；Unit 2 Water；Unit 3 Electricity
- Module 2 Mass media：Unit 4 Newspapers；Unit 5 Magazine articles
- Module 3 Leisure time：Unit 6 Travel；Unit 7 Poems

### 9A 九年级第一学期
- Module 1 Myths, traditions and opinions：Unit 1 Ancient Greece；Unit 2 Traditional skills；Unit 3 Pets
- Module 2 Computers vs humans：Unit 4 Computers；Unit 5 The human brain
- Module 3 Fighting crime：Unit 6 Detectives；Unit 7 Escaping from kidnappers

### 9B 九年级第二学期
- Module 1 Environment and life：Unit 1 Saving the Earth；Unit 2 Life in the future
- Module 2 Recreation and entertainment：Unit 3 Going places；Unit 4 All about films and TV；Unit 5 A story by Mark Twain

## 五、映射约定

- 章（chapter）= Module：c1/c2/c3。
- 知识点（kp）= Unit：每单元一个知识点，编号在章内连续（kp01…）。
- 小节号（section.no）= `Unit 1`、`Unit 2`…，用于地图页按教材原始顺序展示。
- 题型按中考试卷口径归为四类：选择 / 填空 / 解答 / 综合与实践。
- 内容以「核心词汇 + 语法要点」为主轴，配疑难点与三级脚手架，只读展示，不记录作答。

## 六、待核实

- 单元内课时与板块（Reading / Grammar / Listening / Speaking / Writing / More practice）的精确标题以纸质教材为准。
- 部分单元标题存在印刷差异（如 `Staging healthy` / `Staying healthy`、`All about films and TV` / `All about films`），本目录取多来源一致写法。
