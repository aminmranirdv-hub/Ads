# Make publishing setup (us2.make.com, team "My Team" 3583100, free plan = max 2 active scenarios)
- Scenario 7322450 "ZOOM OUT – publish video": Webhook → Router → [FB Reel (Page ZOOM OUT 1430860443451316)] [IG Reel @zoomoout 17841444512527919 from public video_url] [YouTube upload] [response]
  - field `platforms` (default "fb,ig,yt") selects targets.
  - video_url = raw.githubusercontent.com/.../media/<name>.mp4 (videos committed under media/, faststart).
- Tool 7323722 "ZOOM OUT – list Instagram posts" (for analytics).
- Webhook hook id 3149224; URL kept in env ZOOMOUT_MAKE_WEBHOOK, never in the repo.
- Connections: FB+IG 12699468 (Amine profile), YouTube 12698157 (channel currently "M'rani Family", to be renamed ZOOM OUT).
