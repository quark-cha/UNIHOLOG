#!/usr/bin/env python3
from gi.repository import Gimp, GObject

def create_book_cover_template(procedure, run_mode, image, drawable,
                               binding_type, interior_type, paper_type,
                               page_count, trim_size, dpi):

    # Trim sizes
    trim_options = [
        (6, 9),
        (5.5, 8.5),
        (5.25, 8),
        (5, 8),
        (8, 10),
        (8.5, 11)
    ]

    trim_width, trim_height = trim_options[trim_size]

    # Spine calculation
    if paper_type == 0:
        thickness = 0.0025 if interior_type == 0 else 0.0057
    else:
        thickness = 0.0025

    spine_width = max(0.06, page_count * thickness)

    bleed = 0.125
    margin = 0.125

    cover_width = (trim_width * 2) + spine_width + (bleed * 2)
    cover_height = trim_height + (bleed * 2)

    width_px = int(cover_width * dpi)
    height_px = int(cover_height * dpi)

    bleed_px = int(bleed * dpi)
    margin_px = int(margin * dpi)
    trim_width_px = int(trim_width * dpi)
    spine_width_px = int(spine_width * dpi)

    # Create image
    img = Gimp.Image.new(width_px, height_px, Gimp.ImageBaseType.RGB)
    layer = Gimp.Layer.new(img, "Background", width_px, height_px,
                           Gimp.ImageType.RGB_IMAGE, 100, Gimp.LayerMode.NORMAL)

    img.insert_layer(layer, None, 0)
    Gimp.context_set_background((255, 255, 255))
    layer.fill(Gimp.FillType.BACKGROUND)

    img.set_resolution(dpi, dpi)

    # Vertical guides
    img.add_vguide(bleed_px)
    img.add_vguide(bleed_px + margin_px)
    img.add_vguide((bleed_px + trim_width_px) - margin_px)
    img.add_vguide(bleed_px + trim_width_px)
    img.add_vguide(bleed_px + trim_width_px + spine_width_px)
    img.add_vguide(bleed_px + trim_width_px + spine_width_px + margin_px)
    img.add_vguide(width_px - bleed_px - margin_px)
    img.add_vguide(width_px - bleed_px)

    # Horizontal guides
    img.add_hguide(bleed_px)
    img.add_hguide(bleed_px + margin_px)
    img.add_hguide(height_px - bleed_px - margin_px)
    img.add_hguide(height_px - bleed_px)

    Gimp.Display.new(img)

    return procedure.new_return_values(Gimp.PDBStatusType.SUCCESS, None)


class BookCoverPlugin(Gimp.PlugIn):

    def do_query_procedures(self):
        return ["python-fu-book-cover-template"]

    def do_create_procedure(self, name):
        procedure = Gimp.ImageProcedure.new(self, name,
                                            Gimp.PDBProcType.PLUGIN,
                                            create_book_cover_template, None)

        procedure.set_menu_label("Amazon Book Cover Template…")
        procedure.set_menu_path("<Image>/File/Create")

        procedure.add_int_argument("binding_type", "Binding", "", 0, 1, 0,
                                   GObject.ParamFlags.READWRITE)
        procedure.add_int_argument("interior_type", "Interior", "", 0, 1, 0,
                                   GObject.ParamFlags.READWRITE)
        procedure.add_int_argument("paper_type", "Paper", "", 0, 1, 0,
                                   GObject.ParamFlags.READWRITE)
        procedure.add_int_argument("page_count", "Pages", "", 24, 9999, 100,
                                   GObject.ParamFlags.READWRITE)
        procedure.add_int_argument("trim_size", "Trim", "", 0, 5, 0,
                                   GObject.ParamFlags.READWRITE)
        procedure.add_int_argument("dpi", "DPI", "", 72, 1200, 300,
                                   GObject.ParamFlags.READWRITE)

        return procedure


Gimp.main(BookCoverPlugin.__gtype__, sys.argv)