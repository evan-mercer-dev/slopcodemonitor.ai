#!/usr/bin/env python3
"""Query any GitHub owner/repo against the 7,135-repo SlopCodeMonitor manifest."""
import json, sys, urllib.request

def lookup(slug: str) -> None:
    req = urllib.request.Request('https://slopcodemonitor.ai/badges/manifest.json', headers={'User-Agent': 'scm-cli/1.0'})
    data = json.loads(urllib.request.urlopen(req, timeout=15).read().decode())
    entry = data.get('repos', {}).get(slug.lower())
    if not entry:
        print(f'{slug} not yet indexed - suggest at https://github.com/evan-mercer-dev/slopcodemonitor.ai/issues/new/choose')
        return
    print(json.dumps({
        'repository': entry['name'],
        'pattern_signal_score': entry['score'],
        'band': entry['band'],
        'report_url': 'https://slopcodemonitor.ai/' + entry['report'].lstrip('/'),
    }, indent=2))

if __name__ == '__main__':
    lookup(sys.argv[1] if len(sys.argv) > 1 else 'kubernetes/kubernetes')
