"""Read-only Topic 22 example. No API calls, file deletion or input mutation."""
import csv,sys
from pathlib import Path

def classify(source):
    reader=csv.DictReader(source)
    if not {'device','days_since_seen','owner'}.issubset(reader.fieldnames or []):
        raise ValueError('Missing required headers: device, days_since_seen, owner')
    result=[]
    for row in reader:
        age=row['days_since_seen']
        try:
            numeric=int(age)
            if numeric<0: raise ValueError('negative age')
            status='candidate' if numeric>90 else 'current'
        except (ValueError,TypeError): status='review'
        result.append((row['device'],status))
    return result

if __name__=='__main__':
    if len(sys.argv)!=2: raise SystemExit('Usage: python report_stale_devices.py input.csv')
    with Path(sys.argv[1]).open(newline='') as source:
        try: result=classify(source)
        except ValueError as error: raise SystemExit(str(error))
    writer=csv.writer(sys.stdout);writer.writerow(['device','status']);writer.writerows(result)
