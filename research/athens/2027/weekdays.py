import datetime as dt
for d in ['2027-01-01','2027-01-06','2027-03-25','2027-05-01','2027-05-03','2027-08-15','2027-10-28','2027-12-25','2027-12-26','2027-01-02','2027-04-26','2027-05-07','2027-06-22','2027-08-31','2027-01-07']:
    x = dt.date.fromisoformat(d)
    print(d, x.strftime('%A'))
sats = [dt.date(2027,1,1)+dt.timedelta(days=i) for i in range(365)]
sats = [s for s in sats if s.weekday()==5]
print('saturdays', len(sats), 'first', sats[0], 'last', sats[-1])
