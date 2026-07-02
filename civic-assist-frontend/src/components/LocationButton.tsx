interface Props {
    onShare: () => void;
    disabled?: boolean;
}

function LocationButton({
    onShare,
    disabled
}: Props) {

    return (

        <button
            onClick={onShare}
            disabled={disabled}
            className="flex h-11 w-11 items-center justify-center rounded-full border border-slate-300 bg-white transition hover:bg-slate-100"
        >
            📍
        </button>

    );

}

export default LocationButton;