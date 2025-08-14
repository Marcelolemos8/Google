% dimap_parser.pl

:- use_module(library(sgml)).

% Main predicate to parse a DIMAP XML file.
% It takes the file path and returns the parsed data as a Prolog term.
parse_dimap_file(File, DimapData) :-
    load_structure(File, DimapData, [dialect(xml)]).

% Helper predicate to demonstrate usage.
% Extracts the production date from the parsed data.
get_production_date(DimapData, Date) :-
    % The parsed structure is a list of elements. We expect one top-level element.
    [element('Dimap_Document', _, DocElements)] = DimapData,
    member(element('Product_Information', _, ProdInfo), DocElements),
    member(element('Production_Date', _, [Date]), ProdInfo).

% Another helper predicate to get the image file name.
get_image_file(DimapData, FileName) :-
    [element('Dimap_Document', _, DocElements)] = DimapData,
    member(element('Raster_Data', _, RasterInfo), DocElements),
    member(element('Image_File', _, [FileName]), RasterInfo).

% Example usage:
% To run this, start a Prolog interpreter (like SWI-Prolog) and consult this file.
% Then, run the following queries:
%
% ?- parse_dimap_file('sample.dimap.xml', Data), get_production_date(Data, Date).
% % Expected result: Date = '2023-10-27T10:30:00Z'.
%
% ?- parse_dimap_file('sample.dimap.xml', Data), get_image_file(Data, FileName).
% % Expected result: FileName = 'image_data.tif'.
