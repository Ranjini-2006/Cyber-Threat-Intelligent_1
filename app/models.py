from datetime import datetime

def save_threat_ioc(db, ioc_type, ioc_value, threat_level, source, tags=[]):
    """Save IOC to MongoDB"""
    iocs = db.iocs
    iocs.insert_one({
        'type': ioc_type,  # ip, domain, hash
        'value': ioc_value,
        'threat_level': threat_level,  # low, med, high
        'source': source,
        'tags': tags,
        'timestamp': datetime.utcnow()
    })

def get_trends(db, days=30):
    """Get threat trends"""
    from datetime import datetime, timedelta
    pipeline = [
        {'$match': {'timestamp': {'$gte': datetime.utcnow() - timedelta(days=days)}}},
        {'$group': {'_id': {'$dateToString': {'format': '%Y-%m-%d', 'date': '$timestamp'}}, 'count': {'$sum': 1}}},
        {'$sort': {'_id': 1}}
    ]
    trends = list(db.iocs.aggregate(pipeline))
    return trends

def search_iocs(db, query):
    """Search IOCs"""
    iocs = db.iocs
    return list(iocs.find({'$or': [{'value': {'$regex': query, '$options': 'i'}}, {'tags': query}]}))

