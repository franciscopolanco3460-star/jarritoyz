-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Servidor: localhost
-- Tiempo de generación: 30-11-2026 a las 20:03:00
-- Versión del servidor: 8.0.43
-- Versión de PHP: 7.4.9

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Base de datos: `jarrito_hats`
--

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `contiene`
--

CREATE TABLE `contiene` (
  `idcontiene` int NOT NULL,
  `idpedido` int NOT NULL,
  `idproducto` int NOT NULL,
  `idusuario` int NOT NULL,
  `cantidad` float NOT NULL,
  `preciounitario` float NOT NULL,
  `subtotal` int NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_spanish_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `gestiona`
--

CREATE TABLE `gestiona` (
  `idgestiona` int NOT NULL,
  `idusuario` int NOT NULL,
  `idproducto` int NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_spanish_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `pedido`
--

CREATE TABLE `pedido` (
  `idpedido` int NOT NULL,
  `fecha` datetime NOT NULL,
  `estado` varchar(40) CHARACTER SET utf8mb4 COLLATE utf8mb4_spanish_ci NOT NULL,
  `total` int NOT NULL,
  `metodopago` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_spanish_ci NOT NULL,
  `estatuspago` varchar(60) CHARACTER SET utf8mb4 COLLATE utf8mb4_spanish_ci NOT NULL,
  `direccionenvio` varchar(60) CHARACTER SET utf8mb4 COLLATE utf8mb4_spanish_ci NOT NULL,
  `telefono` int NOT NULL,
  `paqueteria` varchar(60) CHARACTER SET utf8mb4 COLLATE utf8mb4_spanish_ci NOT NULL,
  `numeroguia` int NOT NULL,
  `estatusenvio` varchar(60) CHARACTER SET utf8mb4 COLLATE utf8mb4_spanish_ci NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_spanish_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `producto`
--

CREATE TABLE `producto` (
  `idproducto` int NOT NULL,
  `nombre` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_spanish_ci NOT NULL,
  `descripcion` varchar(150) CHARACTER SET utf8mb4 COLLATE utf8mb4_spanish_ci NOT NULL,
  `categoria` varchar(60) CHARACTER SET utf8mb4 COLLATE utf8mb4_spanish_ci NOT NULL,
  `precio` float NOT NULL,
  `color` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_spanish_ci NOT NULL,
  `talla` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_spanish_ci NOT NULL,
  `stock` int NOT NULL,
  `imagen` varchar(500) CHARACTER SET utf8mb4 COLLATE utf8mb4_spanish_ci NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_spanish_ci;

--
-- Volcado de datos para la tabla `producto`
--

INSERT INTO `producto` (`idproducto`, `nombre`, `descripcion`, `categoria`, `precio`, `color`, `talla`, `stock`, `imagen`) VALUES
(2, 'Gorra Barbas Hats Snapback Negro Clasico', 'Snapback negra de visera plana con logo bordado en 3D al frente. Ideal para uso diario y estilo urbano.', 'Gorra Snapback', 429, 'Negro', 'Ajustable', 85, 'barbas_snap_neg.jpg'),
(3, 'Gorra Barbas Hats Dad Hat Agave', 'Dad hat de algodÃ³n lavado con bordado de agave azul. Visera curva, banda trasera con hebilla metÃ¡lica.', 'Gorra Dad Hat', 399, 'Beige', 'Unitalla', 70, 'barbas_dad_agave.jpg'),
(4, 'Gorra Barbas Hats Trucker Catrina', 'Trucker con bordado de calavera catrina inspirado en el DÃ­a de Muertos. Malla transpirable y snapback.', 'Gorra Trucker', 459, 'Negro con rojo', 'Ajustable', 45, 'barbas_catrina.jpg'),
(5, 'Gorra Barbas Hats Snapback Aguila', 'Snapback con Ã¡guila mexicana bordada en hilo dorado sobre panel frontal estructurado.', 'Gorra Snapback', 449, 'Verde olivo', 'Ajustable', 50, 'barbas_aguila.jpg'),
(6, 'Gorra Barbas Hats Curva Guadalajara 33', 'Gorra curva de poliÃ©ster con parche \'GDL 33\' en relieve, homenaje a Guadalajara. Cierre de velcro.', 'Gorra Curva', 419, 'Azul marino', 'Ajustable', 40, 'barbas_gdl33.jpg'),
(7, 'Gorra Barbas Hats Trucker Nopal', 'Trucker con nopal bordado al frente y malla verde trasera. DiseÃ±o inspirado en la cultura mexicana.', 'Gorra Trucker', 439, 'Verde', 'Ajustable', 38, 'barbas_nopal.jpg'),
(8, 'Gorra Barbas Hats Dad Hat Lucha Libre', 'Dad hat con mÃ¡scara de luchador bordada. AlgodÃ³n suave, visera curva y cierre ajustable de tela.', 'Gorra Dad Hat', 409, 'Rojo', 'Unitalla', 55, 'barbas_lucha.jpg'),
(9, 'Gorra Charly Deportiva Negra Logo', 'Gorra deportiva de poliÃ©ster ligero con logo Charly bordado. Banda interna absorbente de sudor.', 'Gorra Deportiva', 249, 'Negro', 'Unitalla', 120, 'charly_dep_neg.jpg'),
(10, 'Gorra Charly Running Azul Marino', 'Gorra para correr con tela de secado rÃ¡pido y perforaciones laterales. Logo reflejante en la parte trasera.', 'Gorra Deportiva', 279, 'Azul marino', 'Ajustable', 90, 'charly_run_azul.jpg'),
(11, 'Gorra Charly Training Blanca', 'Gorra de entrenamiento en blanco con visera pre-curva, ligera y transpirable. Cierre ajustable de velcro.', 'Gorra Deportiva', 239, 'Blanco', 'Ajustable', 100, 'charly_train_bl.jpg'),
(12, 'Gorra Charly Tricolor Mexico', 'Gorra con detalles en verde, blanco y rojo, escudo bordado y cierre ajustable. Perfecta para apoyar al Tri.', 'Gorra Futbol', 269, 'Verde, blanco y rojo', 'Ajustable', 110, 'charly_tricolor.jpg'),
(13, 'Gorra Pirma Beisbolera Roja', 'Gorra clÃ¡sica de bÃ©isbol en algodÃ³n con logo Pirma bordado. Seis paneles y cierre ajustable de tela.', 'Gorra Beisbolera', 229, 'Rojo', 'Ajustable', 95, 'pirma_beis_roja.jpg'),
(14, 'Gorra Pirma Deportiva Gris', 'Gorra deportiva gris jaspe con visera curva. Tela suave y ligera para uso diario o entrenamiento.', 'Gorra Deportiva', 219, 'Gris', 'Unitalla', 80, 'pirma_dep_gris.jpg'),
(15, 'Gorra Pirma Futbol Tricolor', 'Gorra de fÃºtbol con franjas tricolores y escudo bordado frontal. Cierre ajustable con hebilla.', 'Gorra Futbol', 249, 'Verde, blanco y rojo', 'Ajustable', 75, 'pirma_fut_tri.jpg'),
(16, 'Gorra Pirma Trucker Negra Malla', 'Trucker negra con panel frontal liso y malla trasera. Logo Pirma en relieve y cierre snapback.', 'Gorra Trucker', 239, 'Negro', 'Ajustable', 65, 'pirma_truck_neg.jpg'),
(17, 'Gorra Tardan Charra Beige', 'Gorra estilo charro en gabardina beige con detalle de piel en la visera. Acabado artesanal jalisciense.', 'Gorra Charra', 389, 'Beige', 'M/L', 35, 'tardan_charra.jpg'),
(18, 'Gorra Tardan Western Cafe', 'Gorra western en tela de lona color cafÃ© con costuras contrastantes y banda interior de algodÃ³n.', 'Gorra Western', 369, 'CafÃ©', 'L/XL', 30, 'tardan_western.jpg'),
(19, 'Gorra Tardan Piel Vaquera Negra', 'Gorra con panel frontal de piel sintÃ©tica negra y bordado de herradura. Estilo vaquero mexicano.', 'Gorra Western', 429, 'Negro', 'M/L', 28, 'tardan_piel_neg.jpg'),
(20, 'Gorra Tardan Trucker Rodeo', 'Trucker con parche de jinete de rodeo y malla trasera color arena. Cierre snapback resistente.', 'Gorra Trucker', 349, 'Arena y cafÃ©', 'Ajustable', 42, 'tardan_rodeo.jpg'),
(21, 'Gorra Corona Extra Playera Azul', 'Gorra ligera en azul con logo Corona Extra bordado. Ideal para playa y dÃ­as soleados.', 'Gorra Promocional', 199, 'Azul', 'Unitalla', 150, 'corona_azul.jpg'),
(22, 'Gorra Corona Dad Hat Beige', 'Dad hat de algodÃ³n beige con corona bordada al frente. Visera curva y cierre de hebilla.', 'Gorra Dad Hat', 219, 'Beige', 'Unitalla', 130, 'corona_dad_beige.jpg'),
(23, 'Gorra Tecate Trucker Roja', 'Trucker roja con logo Tecate en el frente y malla trasera negra. Cierre snapback ajustable.', 'Gorra Trucker', 189, 'Rojo', 'Ajustable', 140, 'tecate_truck_roj.jpg'),
(24, 'Gorra Tecate Snapback Negra', 'Snapback negra con logo Tecate bordado en rojo y blanco. Visera plana y panel estructurado.', 'Gorra Snapback', 209, 'Negro', 'Ajustable', 115, 'tecate_snap_neg.jpg'),
(25, 'Gorra Modelo Especial Dorada', 'Gorra en tono dorado mate con logo Modelo Especial bordado. Cierre ajustable de velcro.', 'Gorra Promocional', 219, 'Dorado', 'Ajustable', 100, 'modelo_dorada.jpg'),
(26, 'Gorra Negra Modelo Snapback', 'Snapback negra con logo Negra Modelo en hilo dorado. Visera plana, forro interno suave.', 'Gorra Snapback', 229, 'Negro y dorado', 'Ajustable', 90, 'negramodelo_snap.jpg'),
(27, 'Gorra Victoria Trucker Roja', 'Trucker en rojo con parche Cerveza Victoria al frente. Malla transpirable y cierre snapback.', 'Gorra Trucker', 189, 'Rojo', 'Ajustable', 105, 'victoria_truck.jpg'),
(28, 'Gorra Jose Cuervo Tequilera Negra', 'Gorra negra con logo del cuervo bordado en blanco. Homenaje a la tradiciÃ³n tequilera de Jalisco.', 'Gorra Tequilera', 299, 'Negro', 'Ajustable', 60, 'cuervo_negra.jpg'),
(29, 'Gorra Jose Cuervo Dad Hat Agave', 'Dad hat color arena con bordado de agave y logo Cuervo. AlgodÃ³n lavado y hebilla metÃ¡lica.', 'Gorra Dad Hat', 289, 'Arena', 'Unitalla', 55, 'cuervo_dad_agave.jpg'),
(30, 'Gorra Sauza Trucker Verde', 'Trucker verde con logo Sauza en el frente y malla trasera. Cierre snapback y visera semicurva.', 'Gorra Trucker', 259, 'Verde', 'Ajustable', 48, 'sauza_truck_vrd.jpg'),
(31, 'Gorra Herradura Snapback Verde', 'Snapback verde oscuro con herradura bordada en hilo dorado. Visera plana y panel estructurado.', 'Gorra Tequilera', 319, 'Verde oscuro', 'Ajustable', 44, 'herradura_snap.jpg'),
(32, 'Gorra Chivas Rojiblanca', 'Gorra roja y blanca con escudo del Guadalajara bordado. Visera curva y cierre ajustable.', 'Gorra Futbol', 349, 'Rojo y blanco', 'Ajustable', 125, 'chivas_rojib.jpg'),
(33, 'Gorra Club America Aguila', 'Gorra amarilla con escudo del Club AmÃ©rica bordado al frente. Visera curva y banda ajustable.', 'Gorra Futbol', 349, 'Amarillo', 'Ajustable', 125, 'america_aguila.jpg'),
(34, 'Gorra Pumas UNAM Azul Oro', 'Gorra azul marino con escudo Pumas en hilo dorado. Seis paneles y cierre de velcro.', 'Gorra Futbol', 339, 'Azul y dorado', 'Ajustable', 90, 'pumas_azul_oro.jpg'),
(35, 'Gorra Tigres UANL Felino', 'Gorra amarilla con tigre bordado y detalles azules. Visera curva y cierre ajustable.', 'Gorra Futbol', 339, 'Amarillo y azul', 'Ajustable', 85, 'tigres_felino.jpg'),
(36, 'Gorra Rayados Monterrey Azul', 'Gorra azul marino con franjas y escudo del Monterrey. Tela suave y cierre ajustable.', 'Gorra Futbol', 339, 'Azul marino', 'Ajustable', 85, 'rayados_azul.jpg'),
(37, 'Gorra Cruz Azul La Maquina', 'Gorra azul rey con escudo del Cruz Azul bordado. Visera curva y cierre de hebilla.', 'Gorra Futbol', 329, 'Azul rey', 'Ajustable', 95, 'cruzazul_maq.jpg'),
(38, 'Gorra Atlas FC Rojinegra', 'Gorra rojinegra con zorro bordado al frente. Visera curva y banda ajustable.', 'Gorra Futbol', 329, 'Rojo y negro', 'Ajustable', 70, 'atlas_rojinegra.jpg'),
(39, 'Gorra Toluca FC Diablo Rojo', 'Gorra roja con escudo del Toluca bordado. Panel frontal estructurado y cierre snapback.', 'Gorra Futbol', 329, 'Rojo', 'Ajustable', 60, 'toluca_diablo.jpg'),
(40, 'Gorra Santos Laguna Guerrero', 'Gorra verde y blanca con escudo del Santos Laguna al frente. Visera curva, cierre ajustable.', 'Gorra Futbol', 319, 'Verde y blanco', 'Ajustable', 55, 'santos_guerrero.jpg'),
(41, 'Gorra Charros de Jalisco Beisbol', 'Gorra de bÃ©isbol azul con logo de los Charros de Jalisco. Ajuste cerrado en tela elÃ¡stica.', 'Gorra Beisbolera', 379, 'Azul', '7 1/4', 40, 'charros_beis.jpg'),
(42, 'Gorra Diablos Rojos Mexico', 'Gorra roja con la D clÃ¡sica de los Diablos Rojos del MÃ©xico. Ajuste cerrado, seis paneles.', 'Gorra Beisbolera', 389, 'Rojo', '7 3/8', 50, 'diablos_roja.jpg'),
(43, 'Gorra Sultanes de Monterrey', 'Gorra roja de bÃ©isbol con logo Sultanes bordado. Visera curva y ajuste elÃ¡stico cÃ³modo.', 'Gorra Beisbolera', 379, 'Rojo', '7 1/2', 35, 'sultanes_roja.jpg'),
(44, 'Gorra Tomateros de Culiacan', 'Gorra guinda con la T caracterÃ­stica de los Tomateros bordada. Visera curva y ajuste cerrado.', 'Gorra Beisbolera', 379, 'Guinda', '7 1/4', 40, 'tomateros_guinda.jpg'),
(45, 'Gorra Naranjeros de Hermosillo', 'Gorra naranja de bÃ©isbol con logo Naranjeros bordado en blanco. Ajuste elÃ¡stico y visera curva.', 'Gorra Beisbolera', 369, 'Naranja', '7 3/8', 32, 'naranjeros_nar.jpg'),
(46, 'Gorra Lucha Libre AAA Mascara', 'Snapback negra con mÃ¡scara AAA bordada en hilo plateado. Visera plana y cierre ajustable.', 'Gorra Lucha Libre', 359, 'Negro y plata', 'Ajustable', 65, 'aaa_mascara.jpg'),
(47, 'Gorra Lucha Libre CMLL Roja', 'Gorra roja con logo del Consejo Mundial de Lucha Libre al frente. Cierre snapback.', 'Gorra Lucha Libre', 349, 'Rojo', 'Ajustable', 58, 'cmll_roja.jpg'),
(48, 'Gorra Bimbo Retro Blanca', 'Gorra retro blanca con logo clÃ¡sico de Bimbo bordado. Visera curva y banda ajustable.', 'Gorra Retro', 229, 'Blanco', 'Unitalla', 72, 'bimbo_retro.jpg'),
(49, 'Gorra Sabritas Trucker Amarilla', 'Trucker amarilla con logo Sabritas al frente y malla trasera blanca. Cierre snapback.', 'Gorra Trucker', 199, 'Amarillo', 'Ajustable', 88, 'sabritas_truck.jpg'),
(50, 'Gorra Pacifico Trucker Azul', 'Trucker azul con logo PacÃ­fico y malla trasera. Estilo surfero, cierre snapback ajustable.', 'Gorra Trucker', 199, 'Azul', 'Ajustable', 96, 'pacifico_truck.jpg');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `realiza`
--

CREATE TABLE `realiza` (
  `idrealiza` int NOT NULL,
  `idusuario` int NOT NULL,
  `idpedido` int NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_spanish_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `usuario`
--

CREATE TABLE `usuario` (
  `id` int NOT NULL,
  `nombre` varchar(150) COLLATE utf8mb4_spanish_ci NOT NULL,
  `correo` varchar(150) COLLATE utf8mb4_spanish_ci NOT NULL,
  `clave` varchar(200) COLLATE utf8mb4_spanish_ci NOT NULL,
  `perfil` char(1) CHARACTER SET utf8mb4 COLLATE utf8mb4_spanish_ci NOT NULL DEFAULT 'U'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_spanish_ci;

--
-- Volcado de datos para la tabla `usuario`
--

INSERT INTO `usuario` (`id`, `nombre`, `correo`, `clave`, `perfil`) VALUES
(2, 'jarrito', 'francisco.polanco3460@alumnos.udg.mx', 'scrypt:32768:8:1$vyswkq5JL7y4I389$271326f27da54567e2802f8bebe5a122cb6e6e07e367b98fe558915cc884a2ef84ec8dd5f3c24f31a50ffbc1bce429e8d4a74f4359c8c0091f75ddc08836a8d8', 'A'),
(3, 'justino', 'justino@gmail.com', 'scrypt:32768:8:1$GQ5DTBaLdcJIAl36$448f36c4534ac1d237597ce5fe465d22af089d315b311a10bd2aef6df25efee6a5d8d02f2d5da5182515a2c17ad671973445b73294946ce2188b74e72f367b22', 'U');

--
-- Índices para tablas volcadas
--

--
-- Indices de la tabla `contiene`
--
ALTER TABLE `contiene`
  ADD PRIMARY KEY (`idcontiene`),
  ADD KEY `idusuario` (`idusuario`),
  ADD KEY `idproducto` (`idproducto`),
  ADD KEY `idpedido` (`idpedido`);

--
-- Indices de la tabla `gestiona`
--
ALTER TABLE `gestiona`
  ADD PRIMARY KEY (`idgestiona`),
  ADD KEY `idusuario` (`idusuario`),
  ADD KEY `idproducto` (`idproducto`);

--
-- Indices de la tabla `pedido`
--
ALTER TABLE `pedido`
  ADD PRIMARY KEY (`idpedido`);

--
-- Indices de la tabla `producto`
--
ALTER TABLE `producto`
  ADD PRIMARY KEY (`idproducto`);

--
-- Indices de la tabla `realiza`
--
ALTER TABLE `realiza`
  ADD PRIMARY KEY (`idrealiza`),
  ADD KEY `idusuario` (`idusuario`),
  ADD KEY `idpedido` (`idpedido`);

--
-- Indices de la tabla `usuario`
--
ALTER TABLE `usuario`
  ADD PRIMARY KEY (`id`);

--
-- AUTO_INCREMENT de las tablas volcadas
--

--
-- AUTO_INCREMENT de la tabla `usuario`
--
ALTER TABLE `usuario`
  MODIFY `id` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
