<?php
/**
 * The base configuration for WordPress
 *
 * The wp-config.php creation script uses this file during the
 * installation. You don't have to use the web site, you can
 * copy this file to "wp-config.php" and fill in the values.
 *
 * This file contains the following configurations:
 *
 * * MySQL settings
 * * Secret keys
 * * Database table prefix
 * * ABSPATH
 *
 * @link https://wordpress.org/support/article/editing-wp-config-php/
 *
 * @package WordPress
 */

// ** MySQL settings - You can get this info from your web host ** //
/** The name of the database for WordPress */
define( 'DB_NAME', 'i9yer_86sm6d56' );

/** MySQL database username */
define( 'DB_USER', 'i9yer_wtv3m6w5' );

/** MySQL database password */
define( 'DB_PASSWORD', 'Mx735VW?UXX' );

/** MySQL hostname */
define( 'DB_HOST', 'mysql90.conoha.ne.jp' );

/** Database Charset to use in creating database tables. */
define( 'DB_CHARSET', 'utf8' );

/** The Database Collate type. Don't change this if in doubt. */
define( 'DB_COLLATE', '' );

/**
 * Authentication Unique Keys and Salts.
 *
 * Change these to different unique phrases!
 * You can generate these using the {@link https://api.wordpress.org/secret-key/1.1/salt/ WordPress.org secret-key service}
 * You can change these at any point in time to invalidate all existing cookies. This will force all users to have to log in again.
 *
 * @since 2.6.0
 */
define( 'AUTH_KEY',          '4(W-fJqod972DZZUI]>@xyD/2U5Fc`DP1a`6)(L#l^2?&C1@98%Tr;.Q_o?Jk)<;' );
define( 'SECURE_AUTH_KEY',   '[m?nNUsvw<6 B$ppX`Wkrd#c!7,]cg}aA=m8E6MBm+2XK@Hc#pEkRS%zTc>|AwUL' );
define( 'LOGGED_IN_KEY',     'b?*V &|VrsH7>Y936o4klkGgG7`r>J;6J#=fX!<2Xz6qKxG|2qKZ<a7*@pUXZSY!' );
define( 'NONCE_KEY',         'd:_.~^=o78g$7aP,4ZuAS[dhrQ,[ug#UtfEgTpt:Lnl*Ckr/GIE=G61a;(hDx!P-' );
define( 'AUTH_SALT',         'NY9s1Y#o ~ln1C6@~r$Y#mgI5Y7g-OM#qOrFKJa)`$XaGy~k/L QkRs0%_L<{ 6Z' );
define( 'SECURE_AUTH_SALT',  'wsdQIXjCesFGjLpRE]x|)AjTl8pr^5IT0{r~][rjDs2o=$/-1.u[lYi>+Vbvn/?1' );
define( 'LOGGED_IN_SALT',    '#g=vYA!5V`f:s6]0!lifAEa$34;dQJ#].)^yJf2dgK3MR{0 GLguR=!5u,,uKo6_' );
define( 'NONCE_SALT',        '<}+LR,!`%%4-LCj|NY(T%,i9}P}<%9||hWh=$N6>6`U4ro#TB1</u0K70{Hob4#a' );
define( 'WP_CACHE_KEY_SALT', '|9AJxAX]H!b$ife] 6lwp%8-5[cfZHkromOy?T9`^Pp(;PdxT?/fg0~Az^g%8+AY' );

/**
 * WordPress Database Table prefix.
 *
 * You can have multiple installations in one database if you give each
 * a unique prefix. Only numbers, letters, and underscores please!
 */
$table_prefix = 'wp_';

if (isset($_SERVER['HTTP_X_FORWARDED_PROTO']) && $_SERVER['HTTP_X_FORWARDED_PROTO'] === "https") {
    $_SERVER['HTTPS'] = 'on';
    define('FORCE_SSL_LOGIN', true);
    define('FORCE_SSL_ADMIN', true);
}




define( 'CW_DASHBOARD_PLUGIN_SID', 'd2tP3BRT35PYjSMYPNcSx7jO8DJFrZAzwYXYMLO6axtPRrdonDOXJE-dwbjTon2u6isksyFLU60QmPSUV493v_briCSMqVRbD22pPJn1agU.' );
define( 'CW_DASHBOARD_PLUGIN_DID', 'JWYP81Xw_C3GkFKw-q1IikjeDCYHm2gYyA51Yp4hvNXHDVaqu5GZOxCFjihMD2xLJ6BakEwLeEGJd19PXXOYyrZOrEHW1djRtDT386W0mCM.' );
/* That's all, stop editing! Happy publishing. */

/** Absolute path to the WordPress directory. */
if ( ! defined( 'ABSPATH' ) ) {
	define( 'ABSPATH', dirname( __FILE__ ) . '/' );
}

/** Sets up WordPress vars and included files. */
require_once ABSPATH . 'wp-settings.php';
