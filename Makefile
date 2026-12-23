.PHONY: all clean

include $(TOPDIR)/rules.mk

PKG_NAME:=luci-theme-pulse
PKG_VERSION:=1.1.33
PKG_RELEASE:=1
PKG_LICENSE:=Apache-2.0
PKG_MAINTAINER:=seayang888 <sniumail@gmail.com>

LUCI_TITLE:=LuCI Pulse theme (暗夜玻璃 · 磨砂卡片)
LUCI_DEPENDS:=+luci-base
PKG_PROVIDES:=luci-theme

# CSS 由 src/ 拼接而成，详见 tools/build.py
# htdocs、ucode、root 三个目录会被安装到 /www、/usr/share/ucode、/

define Package/$(PKG_NAME)/postinst
#!/bin/sh
[ -n "$${IPKG_INSTROOT}" ] || {
	if [ -f /etc/uci-defaults/80-luci-theme-pulse ]; then
		sh /etc/uci-defaults/80-luci-theme-pulse
	fi
	rm -f /tmp/luci-indexcache* 2>/dev/null
}
exit 0
endef

define Package/$(PKG_NAME)/postrm
#!/bin/sh
[ -n "$${IPKG_INSTROOT}" ] || {
	if [ "$$(uci -q get luci.main.mediaurlbase)" = "/luci-static/pulse" ]; then
		uci -q set luci.main.mediaurlbase='/luci-static/bootstrap'
	fi
	uci -q delete luci.themes.Pulse
	uci -q commit luci
	rm -f /tmp/luci-indexcache* 2>/dev/null
}
exit 0
endef

$(eval $(call BuildPackage,$(PKG_NAME)))
