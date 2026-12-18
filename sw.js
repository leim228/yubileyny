self.addEventListener('install', function (event) {
  self.skipWaiting();
});

self.addEventListener('activate', function (event) {
  event.waitUntil(self.clients.claim());
});

self.addEventListener('notificationclick', function (event) {
  event.notification.close();
  var data = event.notification.data || {};
  var tab = 'orders';
  if (data.url) {
    var parts = String(data.url).split('#');
    if (parts[1]) tab = parts[1];
  }
  var target = 'admin.html#' + tab;
  event.waitUntil(
    self.clients.matchAll({ type: 'window', includeUncontrolled: true }).then(function (list) {
      for (var i = 0; i < list.length; i++) {
        var c = list[i];
        if (c.url && c.url.indexOf('/yubileyny/') !== -1) {
          try { c.focus(); } catch (e) {}
          if (c.postMessage) {
            try { c.postMessage({ yub: 'open', tab: tab }); } catch (e) {}
            return;
          }
          if (c.navigate) {
            return c.navigate(target).catch(function () {});
          }
        }
      }
      if (self.clients.openWindow) return self.clients.openWindow(target);
    })
  );
});
