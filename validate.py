"""Supplemental validation of the original Excel workbook; only aggregates are written."""
import argparse, csv, collections, math
from pathlib import Path
from openpyxl import load_workbook

p=argparse.ArgumentParser()
p.add_argument("workbook", type=Path)
p.add_argument("--out",type=Path,default=Path(__file__).parent)
args=p.parse_args()
args.out.mkdir(parents=True,exist_ok=True)
w=load_workbook(args.workbook,read_only=True,data_only=True)
def rows(name):
    it=w[name].values
    header=next(it)
    return header,it
h,it=rows("apps")
idx={v:i for i,v in enumerate(h)}
apps={}
apps_rows=0
duplicates=0
volumes=collections.Counter()
for row in it:
    apps_rows+=1
    key=row[idx["id"]]
    if key in apps: duplicates+=1
    apps[key]=(row[idx["developer"]],row[idx["rating"]],row[idx["reviews_count"]])
    if isinstance(row[idx["reviews_count"]],(int,float)):
        n=row[idx["reviews_count"]]
        volumes["0" if n==0 else "1–10" if n<=10 else "11–100" if n<=100 else "101–500" if n<=500 else "501+"]+=1
h,it=rows("reviews")
idx={v:i for i,v in enumerate(h)}
# Presence of a nonempty developer_reply is an independent operational definition.
# Candidate helpfulness score = rating * (1 + helpful_count), to compare with the report.
stats={0:[0,0,0,0],1:[0,0,0,0]} # row count, ratings count, ratings sum, replies with date
reviews=unmatched=help_n=help_sum=0
for row in it:
    reviews+=1
    key=row[idx["app_id"]]
    unmatched+= key not in apps
    reply=row[idx["developer_reply"]]
    answered=int(reply is not None and str(reply).strip()!="")
    stat=stats[answered]
    stat[0]+=1
    stat[3]+= row[idx["developer_reply_posted_at"]] is not None
    rating=row[idx["rating"]]
    count=row[idx["helpful_count"]]
    if isinstance(rating,(int,float)):
        stat[1]+=1;stat[2]+=rating
        if isinstance(count,(int,float)):
            help_n+=1; help_sum+=rating*(1+count)
summary={
    "app_rows":apps_rows,
    "unique_nonblank_app_ids":sum(k is not None and k!="" for k in apps),
    "duplicate_app_id_rows":duplicates,
    "review_rows":reviews,
    "review_rows_without_app_match":unmatched,
    "review_rows_with_nonempty_developer_reply":stats[1][0],
    "review_rows_with_no_reply":stats[0][0],
    "reply_rate_percent":round(stats[1][0]/reviews*100,4),
    "candidate_average_helpful_score":round(help_sum/help_n,6),
    "apps_categories_rows":sum(1 for _ in rows("apps_categories")[1]),
    "categories_rows":sum(1 for _ in rows("categories")[1]),
}
def write(name,header,records):
    with (args.out/name).open("w",newline="",encoding="utf-8") as f:
        writer=csv.writer(f);writer.writerow(header);writer.writerows(records)
write("validation_summary.csv",["metric","value"],summary.items())
write("ratings_by_response.csv",["has_nonempty_reply","review_rows","rated_rows","average_rating","rows_with_reply_date"],[(k,v[0],v[1],round(v[2]/v[1],6),v[3]) for k,v in stats.items()])
write("apps_by_review_count.csv",["review_count_band","app_rows"],[(k,volumes[k]) for k in ("0","1–10","11–100","101–500","501+")])
print(summary)
print(stats)
print(volumes)
w.close()
