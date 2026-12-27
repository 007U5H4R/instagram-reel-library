# Transcript — 31 Performance Fixes for a Slow Vibe-Coded App, Framed as One Claude Prompt

<!-- provider: youtube-auto-captions en-orig; language: en-orig -->

00:00–00:13 | Speaker 1
Claude, I don't want my Vibe Coded app to feel slow and lose users. So, please add skeleton loading screens. Serve images in WebP or AVIF. Prevent

00:10–00:25 | Speaker 1
duplicate API calls. Debounce search and autocomplete inputs. Paginate API results. Serve static files through a CDN. Move slow tasks to a background job

00:21–00:36 | Speaker 1
queue. Fix N+1 queries. Enable Brotli or Gzip compression. Cache frequently accessed data with Redis. Remove unused dependencies. Set timeouts for external

00:32–00:45 | Speaker 1
API calls. Stream AI responses token by token. Update the UI before the server responds. Lazy load images below the screen. Run independent requests in

00:43–00:55 | Speaker 1
parallel. Add database indexes for common queries. Trace slow backend requests with OpenTelemetry. Place servers close to the database. Render

00:52–01:05 | Speaker 1
pages on the server or at build time. Load third-party scripts after the page. Split JavaScript by page. Virtualize long lists. Select only the columns you

01:03–01:15 | Speaker 1
need. Use database connection pooling. Prevent unnecessary re-renders. Enable browser caching for static files. Load balance traffic across multiple app

01:13–01:23 | Speaker 1
instances. Self-host fonts and limit font weights. Track real user speed with a performance monitoring tool. Test on slow phones and networks.
