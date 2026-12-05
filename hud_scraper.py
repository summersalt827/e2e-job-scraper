import json

with open("/Users/heyuxian/Desktop/Projects/scraper/hud_jobs_api.json") as f:
    jobs = json.load(f)["jobs"]

print("total jobs:", len(jobs))

for j in jobs[:5]:
    print(j["title"], "|", j["location"], "|", j["department"])

# ── 第2段：过滤出 Singapore/Remote 岗 + 按 department 分组 ──
sg_jobs = [j for j in jobs if "Singapore" in j["location"] or "Remote" in j["location"]]
print("SG/Remote jobs:", len(sg_jobs))

groups = {}
for j in sg_jobs:
    dept = j["department"]
    if dept not in groups:
        groups[dept] = []
    groups[dept].append(j)

for dept, items in groups.items():
    print(dept, "->", len(items), "jobs")

# ── 第3段：三个正则模具 ──
import re

# 模具① 年限：从 "3+ years of experience" 抓出 3
# (\d+)   = 捕获组：一个以上数字，用括号包住=我们要抓的东西
# \+     = 加号本身（+ 在正则里是"重复"符号，要匹配真加号必须转义）
# \s*    = 可能有的空格（"3+ years" 的 + 和 years 之间有一个空格）
years_pat = r"(\d+)\+\s*years"

# 模具② 薪酬：只抓带千分位的真薪酬 "$120,000"（$16M 融资额不抓）
# \$             = 美元符号（转义）
# \d{1,3}        = 千分位前 1-3 位数字
# (?:,\d{3})+    = 非捕获组：",000" 至少一次（(?:...) = 只要分组给 + 用，不抓结果）
salary_pat = r"\$\d{1,3}(?:,\d{3})+"

# 模具③ 远程性：找 Singapore / remote / hybrid 三个词（| = 或）
remote_pat = r"Singapore|remote|hybrid"

# 套模具：遍历 7 个 SG/Remote 岗，每段描述文字抽三样
for j in sg_jobs:
    text = j["descriptionPlain"]
    yrs = re.search(years_pat, text)      # 找第一个匹配
    sal = re.search(salary_pat, text)
    locs = re.findall(remote_pat, text, flags=re.IGNORECASE)  # 找全部匹配，忽略大小写
    print(j["title"], "|",
          yrs.group(1) if yrs else "-",   # 抓到了就取捕获组，没抓到显示 -
          "|",
          sal.group() if sal else "-",
          "|",
          set(x.lower() for x in locs) if locs else "-")   # 先统一小写再 set() 去重
